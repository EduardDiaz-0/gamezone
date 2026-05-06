from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Compra(Base):
    __tablename__ = "compras"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    juego_id = Column(Integer, ForeignKey("juegos.id"))
    precio_pagado = Column(Float, nullable=False)
    fecha_compra = Column(DateTime, default=datetime.utcnow)

    # Relaciones
    usuario = relationship("Usuario", back_populates="compras")
    juego = relationship("Juego", back_populates="compras")
