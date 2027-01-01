# Taskflow API

API REST desarrollada con Python y FastAPI para la gestión de tareas.

## Tecnologías

- Python
- FastAPI
- Uvicorn
- Pydantic

## Arquitectura

- app/main.py: punto de entrada de la aplicación.
- app/routers/: organización de los endpoints por dominio.
- app/schemas/: modelos de validación de datos.
- requirements.txt: dependencias del proyecto.

## Instalación

Crear el entorno virtual:

    python -m venv venv

Activar el entorno virtual:

    .\venv\Scripts\Activate.ps1

Instalar las dependencias:

    python -m pip install -r requirements.txt

## Arranque del servidor

    uvicorn app.main:app --reload

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | /health | Estado del servidor |
| GET | /version | Versión de la API |
| GET | /ping | Comprobación de conectividad |

## Documentación automática

http://127.0.0.1:8000/docs
