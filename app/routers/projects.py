from fastapi import APIRouter
from datetime import datetime, timezone
from app.schemas.projects import ProjectCreate, ProjectRead

router = APIRouter(
    prefix="/projects",
    tags=["projects"]
)


@router.post(
    "",
    response_model=ProjectRead,
    status_code=201,
    summary="Crear un proyecto",
    description="Crea un proyecto simulado."
)
def create_project(project: ProjectCreate):
    return ProjectRead(
        id=1,
        name=project.name,
        description=project.description,
        created_at=datetime.now(timezone.utc)
    )