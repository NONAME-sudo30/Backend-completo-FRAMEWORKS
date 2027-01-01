from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}
    @app.get("/version")
def version():
    return {"version": "1.0.0"}


@app.get("/ping")
def ping():
    return {"message": "pong"}
    from fastapi import FastAPI
from app.routers import system

app = FastAPI(
    title="Taskflow API",
    description="API REST para la gestión de tareas.",
    version="1.0.0"
)

app.include_router(system.router)