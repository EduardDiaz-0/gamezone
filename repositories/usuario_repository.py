from sqlalchemy.orm import Session
from models.usuario import Usuario
from schemas.usuario import UsuarioCreate
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str):
        return self.db.query(Usuario).filter(Usuario.email == email).first()

    def get_by_id(self, id: int):
        return self.db.query(Usuario).filter(Usuario.id == id).first()

    def get_all(self):
        return self.db.query(Usuario).filter(Usuario.activo == True).all()

    def create(self, usuario: UsuarioCreate):
        hashed_password = pwd_context.hash(usuario.password)
        db_usuario = Usuario(
            nombre=usuario.nombre,
            email=usuario.email,
            password=hashed_password
        )
        self.db.add(db_usuario)
        self.db.commit()
        self.db.refresh(db_usuario)
        return db_usuario

    def verify_password(self, plain_password: str, hashed_password: str):
        return pwd_context.verify(plain_password, hashed_password)
