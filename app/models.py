# app/models.py
from sqlalchemy import Column, String, Integer
from app.database import Base

class Patient(Base):
    """
    Modelo de base de datos para la tabla 'patients'
    
    Atributos:
    - id: Identificador único (UUID)
    - name: Nombre completo del paciente
    - age: Edad del paciente
    - symptoms: Descripción de síntomas médicos
    """
    __tablename__ = "patients"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    age = Column(Integer)
    symptoms = Column(String)
