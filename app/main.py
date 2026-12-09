
from fastapi import FastAPI

from app.routers.auth import router as auth_router
from app.routers.task import router as task_router
from app.routers.project import router as project_router
from app.routers import test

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
