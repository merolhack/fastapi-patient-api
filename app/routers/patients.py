# app/routers/patients.py
from fastapi import APIRouter, HTTPException, status
from app.models import Patient
from app.database import SessionLocal
import uuid

# Crear router para endpoints de pacientes
router = APIRouter()

# Inicializar sesión de base de datos
db = SessionLocal()

@router.post("/", status_code=201)
async def register_patient(patient: dict):
    """
    Registrar un nuevo paciente en el sistema.
    
    Parámetros:
    - patient: Diccionario con datos del paciente (name, age, symptoms)
    
    Retorna:
    - Datos del paciente con ID generado
    """
    # Generar ID único para el paciente
    patient_id = str(uuid.uuid4())
    
    # Crear objeto de modelo de base de datos
    db_patient = Patient(
        id=patient_id,
        name=patient['name'],
        age=patient['age'],
        symptoms=patient['symptoms']
    )
    
    # Guardar en base de datos
    db.add(db_patient)
    db.commit()
    
    # Retornar datos con ID generado
    return {**patient, "id": patient_id}

@router.get("/")
async def query_patients():
    """
    Consultar todos los pacientes registrados en el sistema.
    
    Retorna:
    - Lista de pacientes con sus datos completos
    """
    # Obtener todos los registros de la tabla patients
    return db.query(Patient).all()

@router.delete("/{patient_id}", status_code=204)
async def delete_patient(patient_id: str):
    """Eliminar un paciente por su ID"""
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Paciente no encontrado"
        )
    db.delete(patient)
    db.commit()
    return
