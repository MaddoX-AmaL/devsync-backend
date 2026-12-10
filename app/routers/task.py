
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.task_model import Task
from app.models.project_model import Project
from app.schemas.task_schema import TaskCreate, TaskResponse, TaskUpdate
from app.core.auth import get_current_user
from app.models.user_model import User

router = APIRouter()


# CREATE TASK
@router.post("/tasks", response_model=TaskResponse)
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_task = Task(
        title=task.title,
        description=task.description,
        completed=False,
        owner_id=current_user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# GET TASKS: SEARCH + FILTER + PAGINATION
@router.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    search: str | None = None,
    status: str | None = None,
    project_id: int | None = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if status is not None and status not in ["completed", "pending"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be completed or pending"
        )

    if skip < 0 or limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Invalid pagination values"
        )

    query = db.query(Task).filter(
        Task.owner_id == current_user.id
    )

    if search and search.strip():
        query = query.filter(
            Task.title.ilike(f"%{search.strip()}%")
        )

    if status == "completed":
        query = query.filter(Task.completed == True)

    elif status == "pending":
        query = query.filter(Task.completed == False)

    if project_id is not None:
        query = query.filter(Task.project_id == project_id)

    return query.offset(skip).limit(limit).all()


# UPDATE TASK
@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id
    ).first()

    if not existing_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    existing_task.title = task.title
    existing_task.description = task.description
    existing_task.completed = task.completed

    db.commit()
    db.refresh(existing_task)

    return existing_task


# DELETE TASK
@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_task = db.query(Task).filter(
        Task.id == task_id,
        Task.owner_id == current_user.id
    ).first()

    if not existing_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(existing_task)
    db.commit()

    return {"message": "Task deleted successfully"}


# COMPLETED TASKS
@router.get("/tasks/completed", response_model=list[TaskResponse])
def get_completed_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Task).filter(
        Task.owner_id == current_user.id,
        Task.completed == True
    ).all()


# PENDING TASKS
@router.get("/tasks/pending", response_model=list[TaskResponse])
def get_pending_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Task).filter(
        Task.owner_id == current_user.id,
        Task.completed == False
    ).all()


# TASK STATISTICS
@router.get("/tasks/stats")
def get_task_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    total = db.query(Task).filter(
        Task.owner_id == current_user.id
    ).count()

    completed = db.query(Task).filter(
        Task.owner_id == current_user.id,
        Task.completed == True
    ).count()

    pending = db.query(Task).filter(
        Task.owner_id == current_user.id,
        Task.completed == False
    ).count()

    return {
        "total": total,
        "completed": completed,
        "pending": pending
    }


# CREATE TASK INSIDE A PROJECT
@router.post(
    "/projects/{project_id}/tasks",
    response_model=TaskResponse
)
def create_project_task(
    project_id: int,
    task: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.owner_id == current_user.id
    ).first()

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    new_task = Task(
        title=task.title,
        description=task.description,
        completed=False,
        owner_id=current_user.id,
        project_id=project.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# GET TASKS INSIDE A PROJECT
@router.get(
    "/projects/{project_id}/tasks",
    response_model=list[TaskResponse]
)
def get_project_tasks(
    project_id: int,
    search: str | None = None,
    status: str | None = None,
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    project = db.query(Project).filter(
        Project.id == project_id,
        Project.owner_id == current_user.id
    ).first()

    if not project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    if status is not None and status not in ["completed", "pending"]:
        raise HTTPException(
            status_code=400,
            detail="Status must be completed or pending"
        )

    if skip < 0 or limit < 1 or limit > 100:
        raise HTTPException(
            status_code=400,
            detail="Invalid pagination values"
        )

    query = db.query(Task).filter(
        Task.project_id == project_id,
        Task.owner_id == current_user.id
    )

    if search and search.strip():
        query = query.filter(
            Task.title.ilike(f"%{search.strip()}%")
        )

    if status == "completed":
        query = query.filter(Task.completed == True)

    elif status == "pending":
        query = query.filter(Task.completed == False)

    return query.offset(skip).limit(limit).all()
