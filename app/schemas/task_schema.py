
from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: str


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    completed: bool
    owner_id: int
    project_id: int | None

    class Config:
        from_attributes = True


class TaskUpdate(BaseModel):
    title: str
    description: str
    completed: bool
