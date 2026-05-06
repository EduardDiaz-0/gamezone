from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.usuario_service import UsuarioService
from schemas.usuario import UsuarioCreate, UsuarioLogin, UsuarioResponse
from typing import List

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])

@router.post("/registro", response_model=UsuarioResponse)
def registrar(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    return UsuarioService(db).registrar(usuario)

@router.post("/login")
def login(datos: UsuarioLogin, db: Session = Depends(get_db)):
    return UsuarioService(db).login(datos)

@router.get("/", response_model=List[UsuarioResponse])
def get_all(db: Session = Depends(get_db)):
    return UsuarioService(db).get_all()
