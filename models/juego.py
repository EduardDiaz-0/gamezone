from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Juego(Base):
    __tablename__ = "juegos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String, nullable=True)
    precio = Column(Float, nullable=False)
    imagen_url = Column(String, nullable=True)
    download_url = Column(String, nullable=False)
    plataforma = Column(String, nullable=False)
    activo = Column(Boolean, default=True)
    fecha_creacion = Column(DateTime, default=datetime.utcnow)
    categoria_id = Column(Integer, ForeignKey("categorias.id"))

    # Relaciones
    categoria = relationship("Categoria", back_populates="juegos")
    compras = relationship("Compra", back_populates="juego")
    biblioteca = relationship("Biblioteca", back_populates="juego")
