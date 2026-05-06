from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.compra_service import CompraService
from schemas.compra import CompraResponse, BibliotecaResponse
from typing import List

router = APIRouter(prefix="/compras", tags=["Compras"])

@router.post("/{usuario_id}/{juego_id}", response_model=CompraResponse)
def comprar(usuario_id: int, juego_id: int, db: Session = Depends(get_db)):
    return CompraService(db).comprar(usuario_id, juego_id)

@router.get("/usuario/{usuario_id}", response_model=List[CompraResponse])
def get_compras(usuario_id: int, db: Session = Depends(get_db)):
    return CompraService(db).get_compras_usuario(usuario_id)

@router.get("/biblioteca/{usuario_id}", response_model=List[BibliotecaResponse])
def get_biblioteca(usuario_id: int, db: Session = Depends(get_db)):
    return CompraService(db).get_biblioteca(usuario_id)
