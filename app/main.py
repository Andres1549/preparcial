from fastapi import FastAPI
from .db import engine, Base
from .routers import vehiculos, ciudades, rutas

app = FastAPI(title="Proyecto Transporte - Catálogo de Rutas")

# Create DB tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(vehiculos.router)
app.include_router(ciudades.router)
app.include_router(rutas.router)

@app.get("/")
def read_root():
    return {"msg": "Proyecto Transporte - API de Catálogo de Rutas. Punto de partida fijo: Bogotá"}
