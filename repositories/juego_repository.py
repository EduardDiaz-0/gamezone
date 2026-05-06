from sqlalchemy.orm import Session
from models.juego import Juego
from schemas.juego import JuegoCreate

class JuegoRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Juego).filter(Juego.activo == True).all()

    def get_by_id(self, id: int):
        return self.db.query(Juego).filter(Juego.id == id).first()

    def get_by_categoria(self, categoria_id: int):
        return self.db.query(Juego).filter(
            Juego.categoria_id == categoria_id,
            Juego.activo == True
        ).all()

    def create(self, juego: JuegoCreate):
        db_juego = Juego(**juego.model_dump())
        self.db.add(db_juego)
        self.db.commit()
        self.db.refresh(db_juego)
        return db_juego

    def update(self, id: int, juego: JuegoCreate):
        db_juego = self.get_by_id(id)
        if db_juego:
            for key, value in juego.model_dump().items():
                setattr(db_juego, key, value)
            self.db.commit()
            self.db.refresh(db_juego)
        return db_juego

    def delete(self, id: int):
        db_juego = self.get_by_id(id)
        if db_juego:
            db_juego.activo = False
            self.db.commit()
        return db_juego
