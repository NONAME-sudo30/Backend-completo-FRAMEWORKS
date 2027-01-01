from datetime import datetime
from pydantic import BaseModel


class ProjectCreate(BaseModel):
    name: str
    description: str


class ProjectRead(ProjectCreate):
    id: int
    created_at: datetime