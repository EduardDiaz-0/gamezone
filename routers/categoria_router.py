from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.categoria_service import CategoriaService
from schemas.categoria import CategoriaCreate, CategoriaResponse
from typing import List

router = APIRouter(prefix="/categorias", tags=["Categorias"])

@router.get("/", response_model=List[CategoriaResponse])
def get_all(db: Session = Depends(get_db)):
    return CategoriaService(db).get_all()

@router.get("/{id}", response_model=CategoriaResponse)
def get_by_id(id: int, db: Session = Depends(get_db)):
    return CategoriaService(db).get_by_id(id)

@router.post("/", response_model=CategoriaResponse)
def create(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    return CategoriaService(db).create(categoria)

@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return CategoriaService(db).delete(id)
