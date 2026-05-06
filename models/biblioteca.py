from sqlalchemy import Column, Integer, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Biblioteca(Base):
    __tablename__ = "biblioteca"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    juego_id = Column(Integer, ForeignKey("juegos.id"))
    fecha_adquisicion = Column(DateTime, default=datetime.utcnow)
    acceso_descarga = Column(Boolean, default=True)

    # Relaciones
    usuario = relationship("Usuario", back_populates="biblioteca")
    juego = relationship("Juego", back_populates="biblioteca")
