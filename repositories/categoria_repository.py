from sqlalchemy.orm import Session
from models.categoria import Categoria
from schemas.categoria import CategoriaCreate

class CategoriaRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Categoria).filter(Categoria.activo == True).all()

    def get_by_id(self, id: int):
        return self.db.query(Categoria).filter(Categoria.id == id).first()

    def create(self, categoria: CategoriaCreate):
        db_categoria = Categoria(**categoria.model_dump())
        self.db.add(db_categoria)
        self.db.commit()
        self.db.refresh(db_categoria)
        return db_categoria

    def delete(self, id: int):
        db_categoria = self.get_by_id(id)
        if db_categoria:
            db_categoria.activo = False
            self.db.commit()
        return db_categoria
