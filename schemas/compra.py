from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from schemas.juego import JuegoResponse

class CompraBase(BaseModel):
    juego_id: int

class CompraCreate(CompraBase):
    pass

class CompraResponse(CompraBase):
    id: int
    usuario_id: int
    precio_pagado: float
    fecha_compra: datetime
    juego: JuegoResponse

    class Config:
        from_attributes = True

class BibliotecaResponse(BaseModel):
    id: int
    juego: JuegoResponse
    fecha_adquisicion: datetime
    acceso_descarga: bool

    class Config:
        from_attributes = True
