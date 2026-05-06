from repositories.categoria_repository import CategoriaRepository
from schemas.categoria import CategoriaCreate
from fastapi import HTTPException, status

class CategoriaService:
    def __init__(self, db):
        self.repo = CategoriaRepository(db)

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, id: int):
        categoria = self.repo.get_by_id(id)
        if not categoria:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Categoría no encontrada"
            )
        return categoria

    def create(self, categoria: CategoriaCreate):
        return self.repo.create(categoria)

    def delete(self, id: int):
        categoria = self.repo.delete(id)
        if not categoria:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Categoría no encontrada"
            )
        return {"message": "Categoría eliminada correctamente"}
