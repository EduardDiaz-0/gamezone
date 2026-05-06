from repositories.usuario_repository import UsuarioRepository
from schemas.usuario import UsuarioCreate, UsuarioLogin
from jose import jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, status

SECRET_KEY = "gamezone_secret_key_2024"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

class UsuarioService:
    def __init__(self, db):
        self.repo = UsuarioRepository(db)

    def registrar(self, usuario: UsuarioCreate):
        existing = self.repo.get_by_email(usuario.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El email ya está registrado"
            )
        return self.repo.create(usuario)

    def login(self, datos: UsuarioLogin):
        usuario = self.repo.get_by_email(datos.email)
        if not usuario:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas"
            )
        if not self.repo.verify_password(datos.password, usuario.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Credenciales incorrectas"
            )
        token = self._crear_token({"sub": str(usuario.id), "email": usuario.email, "es_admin": usuario.es_admin})
        return {"access_token": token, "token_type": "bearer"}

    def _crear_token(self, data: dict):
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    def get_all(self):
        return self.repo.get_all()
