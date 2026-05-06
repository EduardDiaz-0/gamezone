import mercadopago
from config import MERCADOPAGO_ACCESS_TOKEN
from repositories.juego_repository import JuegoRepository
from repositories.compra_repository import CompraRepository
from fastapi import HTTPException, status

sdk = mercadopago.SDK(MERCADOPAGO_ACCESS_TOKEN)

class PagoService:
    def __init__(self, db):
        self.juego_repo = JuegoRepository(db)
        self.compra_repo = CompraRepository(db)

    def crear_preferencia(self, usuario_id: int, juego_id: int):
        juego = self.juego_repo.get_by_id(juego_id)
        if not juego:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Juego no encontrado")

        ya_comprado = self.compra_repo.already_purchased(usuario_id, juego_id)
        if ya_comprado:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ya tienes este juego")

        preference_data = {
    "items": [
        {
            "title": juego.nombre,
            "quantity": 1,
            "unit_price": float(juego.precio),
            "currency_id": "MXN"
        }
    ],
    "external_reference": f"{usuario_id}_{juego_id}",
    "back_urls": {
        "success": "http://localhost:8000/pagos/success",
        "failure": "http://localhost:8000/pagos/failure",
        "pending": "http://localhost:8000/pagos/failure"
    }
}
        preference_response = sdk.preference().create(preference_data)
        
        # Ver qué devuelve MercadoPago
        print("RESPUESTA MP:", preference_response)
        
        if preference_response["status"] != 201:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error MercadoPago: {preference_response}"
            )

        preference = preference_response["response"]

        return {
            "init_point": preference["init_point"],
            "sandbox_init_point": preference["sandbox_init_point"]
        }

    def confirmar_pago(self, external_reference: str):
        if not external_reference:
            return {"message": "Sin referencia"}

        usuario_id, juego_id = map(int, external_reference.split("_"))

        ya_comprado = self.compra_repo.already_purchased(usuario_id, juego_id)
        if ya_comprado:
            return {"message": "Ya tenías este juego", "redirect": "http://localhost:5173/biblioteca"}

        juego = self.juego_repo.get_by_id(juego_id)
        self.compra_repo.create(usuario_id, juego_id, juego.precio)
        self.compra_repo.add_to_biblioteca(usuario_id, juego_id)

        from fastapi.responses import RedirectResponse
        return RedirectResponse(url="http://localhost:5173/biblioteca")
