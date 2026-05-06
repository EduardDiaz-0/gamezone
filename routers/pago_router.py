from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.pago_service import PagoService

router = APIRouter(prefix="/pagos", tags=["Pagos"])

@router.post("/crear/{usuario_id}/{juego_id}")
def crear_pago(usuario_id: int, juego_id: int, db: Session = Depends(get_db)):
    return PagoService(db).crear_preferencia(usuario_id, juego_id)

@router.get("/success")
def pago_exitoso(payment_id: str = None, status: str = None, external_reference: str = None, db: Session = Depends(get_db)):
    return PagoService(db).confirmar_pago(external_reference)

@router.get("/failure")
def pago_fallido():
    return {"message": "Pago cancelado o fallido"}
