from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base

# Importar modelos explícitamente para que Base los reconozca
from models.usuario import Usuario
from models.categoria import Categoria
from models.juego import Juego
from models.compra import Compra
from models.biblioteca import Biblioteca

from routers import usuario_router, categoria_router, juego_router, compra_router, pago_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GameZone API",
    description="Tienda de videojuegos con licencias digitales",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuario_router.router)
app.include_router(categoria_router.router)
app.include_router(juego_router.router)
app.include_router(compra_router.router)
app.include_router(pago_router.router)

@app.get("/")
def root():
    return {"message": "Bienvenido a GameZone API 🎮"}
