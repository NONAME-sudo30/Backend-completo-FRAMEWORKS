from fastapi import APIRouter
from datetime import datetime, timezone
from app.schemas.tasks import TaskCreate, TaskRead

router = APIRouter(tags=["Tareas"])


@router.post(
    "/tasks",
    response_model=TaskRead,
    status_code=201,
    summary="Crear una tarea",
    description="Crea una tarea simulada sin base de datos."
)
def create_task(task: TaskCreate):
    return TaskRead(
        id=1,
        title=task.title,
        description=task.description,
        project_id=task.project_id,
        completed=False,
        created_at=datetime.now(timezone.utc)
    )