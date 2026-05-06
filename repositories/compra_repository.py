from sqlalchemy.orm import Session
from models.compra import Compra
from models.biblioteca import Biblioteca

class CompraRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_usuario(self, usuario_id: int):
        return self.db.query(Compra).filter(
            Compra.usuario_id == usuario_id
        ).all()

    def already_purchased(self, usuario_id: int, juego_id: int):
        return self.db.query(Compra).filter(
            Compra.usuario_id == usuario_id,
            Compra.juego_id == juego_id
        ).first()

    def create(self, usuario_id: int, juego_id: int, precio: float):
        db_compra = Compra(
            usuario_id=usuario_id,
            juego_id=juego_id,
            precio_pagado=precio
        )
        self.db.add(db_compra)
        self.db.commit()
        self.db.refresh(db_compra)
        return db_compra

    def add_to_biblioteca(self, usuario_id: int, juego_id: int):
        db_biblioteca = Biblioteca(
            usuario_id=usuario_id,
            juego_id=juego_id
        )
        self.db.add(db_biblioteca)
        self.db.commit()
        self.db.refresh(db_biblioteca)
        return db_biblioteca

    def get_biblioteca(self, usuario_id: int):
        return self.db.query(Biblioteca).filter(
            Biblioteca.usuario_id == usuario_id,
            Biblioteca.acceso_descarga == True
        ).all()
