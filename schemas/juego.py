from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class JuegoBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float
    imagen_url: Optional[str] = None
    download_url: str
    plataforma: str
    categoria_id: int

class JuegoCreate(JuegoBase):
    pass

class JuegoResponse(JuegoBase):
    id: int
    activo: bool
    fecha_creacion: datetime

    class Config:
        from_attributes = True
