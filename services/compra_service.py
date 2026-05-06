from repositories.compra_repository import CompraRepository
from repositories.juego_repository import JuegoRepository
from fastapi import HTTPException, status

class CompraService:
    def __init__(self, db):
        self.repo = CompraRepository(db)
        self.juego_repo = JuegoRepository(db)

    def comprar(self, usuario_id: int, juego_id: int):
        # Verificar que el juego existe
        juego = self.juego_repo.get_by_id(juego_id)
        if not juego:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Juego no encontrado"
            )

        # Verificar que no lo haya comprado antes
        ya_comprado = self.repo.already_purchased(usuario_id, juego_id)
        if ya_comprado:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ya compraste este juego"
            )

        # Crear compra
        compra = self.repo.create(usuario_id, juego_id, juego.precio)

        # Agregar a biblioteca
        self.repo.add_to_biblioteca(usuario_id, juego_id)

        return compra

    def get_compras_usuario(self, usuario_id: int):
        return self.repo.get_by_usuario(usuario_id)

    def get_biblioteca(self, usuario_id: int):
        return self.repo.get_biblioteca(usuario_id)
