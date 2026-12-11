
from fastapi import FastAPI

from app.database.database import Base, engine

# Import models so SQLAlchemy registers their tables
from app.models.user_model import User
from app.models.task_model import Task
from app.models.project_model import Project

from app.routers.auth import router as auth_router
from app.routers.task import router as task_router
from app.routers.project import router as project_router
from app.routers import test


# Create database tables if they do not exist
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="DevSync API",
    description="Task and Project Management Backend",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(task_router)
app.include_router(project_router)
app.include_router(test.router)


@app.get("/")
def root():
    return {"message": "DevSync Backend Running"}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "DevSync Backend"
    }
