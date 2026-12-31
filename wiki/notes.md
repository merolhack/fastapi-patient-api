# fastapi-patient-api — Architecture & Security Notes

- **Stack:** FastAPI + SQLAlchemy + Pydantic (`openapi-spec.yaml`, OpenAPI `3.0.0`, 2 paths).
- **Security:** `patients.db` untracked locally via `git rm --cached patients.db` (kept on disk) and ignored via `.gitignore` (`patients.db`, `*.db`). No history rewrite performed.
- **Dependencies:** `requirements.txt` pinned (`fastapi>=0.115.0,<1.0.0`, `uvicorn>=0.32.0,<1.0.0`, `sqlalchemy>=2.0.36,<3.0.0`, `python-multipart>=0.0.18,<1.0.0`, `pydantic>=2.10.0,<3.0.0`). Note: `app/database.py` uses `sqlalchemy.ext.declarative.declarative_base` (still works in SQLAlchemy 2.x with deprecation warning).
