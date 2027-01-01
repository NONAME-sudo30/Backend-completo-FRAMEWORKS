from fastapi import APIRouter
from app.schemas.system import (
    HealthResponse,
    VersionResponse,
    PingResponse
)

router = APIRouter(tags=["Sistema"])


@router.get(
    "/health",
    summary="Estado del servidor",
    description="Comprueba si la API está operativa.",
    response_model=HealthResponse
)
def health():
    return {"status": "ok"}


@router.get(
    "/version",
    summary="Versión de la API",
    description="Devuelve la versión actual de Taskflow API.",
    response_model=VersionResponse
)
def version():
    return {"version": "1.0.0"}


@router.get(
    "/ping",
    summary="Comprobar conectividad",
    description="Comprueba que el servidor responde.",
    response_model=PingResponse
)
def ping():
    return {"message": "pong"}