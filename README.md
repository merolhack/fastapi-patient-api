# API de Gestión de Pacientes Médicos

## Descripción General
Este proyecto implementa una API REST para gestionar información de pacientes médicos, permitiendo el registro y consulta de pacientes con sus síntomas. Desarrollada con Python y FastAPI, la API almacena datos en una base de datos SQLite y sigue los principios RESTful. Es ideal para sistemas de triaje médico o aplicaciones de telemedicina.

```mermaid
graph LR
    A[Cliente/App] -->|POST /patients| B[API FastAPI]
    A -->|GET /patients| B
    A -->|DELETE /patients| B
    C --> D[(SQLite Database)]
    E[Render] -->|Hosting| B
    E[GitHub] -->|CI/CD| D
```

## Funcionalidades Principales
1. **Registro de pacientes**: 
   - Almacena información médica básica (nombre, edad, síntomas)
   - Genera automáticamente un ID único para cada paciente
   
2. **Consulta de pacientes**:
   - Lista todos los pacientes registrados
   - Devuelve información completa incluyendo ID generado

3. **Eliminación de pacientes**:
   - Borra un paciente por su ID único
   - Retorna código 204 cuando es exitoso

4. **Documentación automática**:
   - Interfaz Swagger UI en `/docs`
   - Especificación OpenAPI en `/redoc`

## Modelo de Datos del Paciente
La API utiliza el siguiente modelo JSON para pacientes:

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "name": "María García",
  "age": 35,
  "symptoms": "Fiebre alta y dolor de cabeza"
}
```

- **id**: Identificador único generado automáticamente (UUID v4)
- **name**: Nombre completo del paciente (string)
- **age**: Edad del paciente en años (integer)
- **symptoms**: Descripción de síntomas médicos (string)

## Dependencias y Paquetes
El proyecto utiliza las siguientes dependencias:

| Paquete | Versión | Propósito |
|---------|---------|-----------|
| fastapi | 0.109.0 | Framework principal para la API |
| uvicorn | 0.27.1 | Servidor ASGI para producción |
| sqlalchemy | 2.0.28 | ORM para base de datos |
| python-multipart | 0.0.9 | Manejo de solicitudes multipart |
| pydantic | 2.6.1 | Validación de datos |

## Instalación y Ejecución Local

### Requisitos Previos
- Python 3.11 o superior
- pip (gestor de paquetes de Python)

### Pasos para Ejecutar
1. Clonar el repositorio:
```bash
git clone https://github.com/merolhack/fastapi-patient-api.git
cd fastapi-patient-api
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecutar la aplicación:
```bash
uvicorn app.main:app --reload
```

5. Acceder a la API:
- http://localhost:8000/patients (endpoint principal)
- http://localhost:8000/docs (documentación interactiva)

## Uso de la API

### Registrar un nuevo paciente
```bash
curl -X POST "http://localhost:8000/patients/" \
-H "Content-Type: application/json" \
-d '{"name":"Carlos Sánchez", "age":42, "symptoms":"Dolor abdominal intenso"}'
```

Respuesta esperada:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "Carlos Sánchez",
  "age": 42,
  "symptoms": "Dolor abdominal intenso"
}
```

### Consultar pacientes registrados
```bash
curl "http://localhost:8000/patients/"
```

Respuesta esperada:
```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Carlos Sánchez",
    "age": 42,
    "symptoms": "Dolor abdominal intenso"
  },
  {
    "id": "6ba7b810-9dad-11d1-80b4-00c04fd430c8",
    "name": "Ana Torres",
    "age": 29,
    "symptoms": "Mareos y visión borrosa"
  }
]
```

### Eliminar un paciente existente
```bash
curl -X DELETE "http://localhost:8000/patients/550e8400-e29b-41d4-a716-446655440000"
```

* Respuesta esperada: Código de estado 204 (Sin contenido)

## Despliegue en Render (Hosting Gratuito)

1. **Crear cuenta en Render**:
   - Visitar [render.com](https://render.com) y registrarse con GitHub

2. **Crear nuevo Web Service**:
   - En el dashboard, hacer clic en "New +" > "Web Service"
   - Conectar el repositorio de GitHub con el proyecto

3. **Configurar el servicio**:
   ```yaml
   Name: fastapi-patient-api
   Region: Frankfurt (EU Central) [Gratis]
   Branch: main
   Runtime: Python 3
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn app.main:app --host 0.0.0.0 --port 10000
   ```

4. **Configurar variables de entorno**:
   ```
   PYTHON_VERSION = 3.11.6
   ```

5. **Seleccionar plan gratuito**:
   - Elegir el plan "Free" en Type

6. **Desplegar**:
   - Hacer clic en "Create Web Service"
   - Render construirá e implementará la aplicación automáticamente

7. **Acceder a la API desplegada**:
   - La URL estará disponible en el dashboard de Render
   - Ejemplo: `https://fastapi-patient-api.onrender.com/patients`

## Contribución
Las contribuciones son bienvenidas. Por favor sigue estos pasos:
1. Haz un fork del repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Realiza tus cambios y haz commit (`git commit -am 'Agrega nueva funcionalidad'`)
4. Haz push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## Licencia
Este proyecto está licenciado bajo [MIT License](LICENSE).
