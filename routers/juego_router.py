from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.juego_service import JuegoService
from schemas.juego import JuegoCreate, JuegoResponse
from typing import List

router = APIRouter(prefix="/juegos", tags=["Juegos"])

@router.get("/", response_model=List[JuegoResponse])
def get_all(db: Session = Depends(get_db)):
    return JuegoService(db).get_all()

@router.get("/{id}", response_model=JuegoResponse)
def get_by_id(id: int, db: Session = Depends(get_db)):
    return JuegoService(db).get_by_id(id)

@router.get("/categoria/{categoria_id}", response_model=List[JuegoResponse])
def get_by_categoria(categoria_id: int, db: Session = Depends(get_db)):
    return JuegoService(db).get_by_categoria(categoria_id)

@router.post("/", response_model=JuegoResponse)
def create(juego: JuegoCreate, db: Session = Depends(get_db)):
    return JuegoService(db).create(juego)

@router.put("/{id}", response_model=JuegoResponse)
def update(id: int, juego: JuegoCreate, db: Session = Depends(get_db)):
    return JuegoService(db).update(id, juego)

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return JuegoService(db).delete(id)
