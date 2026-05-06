from repositories.juego_repository import JuegoRepository
from schemas.juego import JuegoCreate
from fastapi import HTTPException, status

class JuegoService:
    def __init__(self, db):
        self.repo = JuegoRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, id: int):
        juego = self.repo.get_by_id(id)
        if not juego:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Juego no encontrado"
            )
        return juego

    def get_by_categoria(self, categoria_id: int):
        return self.repo.get_by_categoria(categoria_id)

    def create(self, juego: JuegoCreate):
        return self.repo.create(juego)

    def update(self, id: int, juego: JuegoCreate):
        db_juego = self.repo.update(id, juego)
        if not db_juego:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Juego no encontrado"
            )
        return db_juego

    def delete(self, id: int):
        juego = self.repo.delete(id)
        if not juego:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Juego no encontrado"
            )
        return {"message": "Juego eliminado correctamente"}
