# app/main.py
from fastapi import FastAPI
from app.routers import patients
from app.database import engine
from app.models import Base

# Crear tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Inicializar aplicación FastAPI
app = FastAPI(
    title="Patient API",
    description="API para gestión de pacientes médicos"
)

# Incluir rutas de pacientes
app.include_router(
    patients.router, 
    prefix="/patients", 
    tags=["patients"]
)