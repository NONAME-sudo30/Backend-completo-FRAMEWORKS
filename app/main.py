from fastapi import FastAPI
from app.routers import system, tasks

app = FastAPI(
    title="Taskflow API",
    description="API REST para la gestión de tareas.",
    version="1.0.0"
)

app.include_router(system.router)
app.include_router(tasks.router)6