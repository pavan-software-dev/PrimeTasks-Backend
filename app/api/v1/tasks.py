from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate
from app.core.security import get_current_user, require_role

router = APIRouter(tags=["Tasks"])


# CREATE TASK
@router.post("/tasks")
def create_task(
    task: TaskCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    new_task = Task(
        title=task.title,
        description=task.description,
        owner_id=user["sub"]
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {
        "success": True,
        "message": "Task created",
        "data": new_task
    }


# GET TASKS (ONLY OWN TASKS)
@router.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    tasks = db.query(Task).filter(Task.owner_id == user["sub"]).all()

    return {
        "success": True,
        "data": tasks
    }


# DELETE TASK (ONLY OWNER)
@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):

    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if str(task.owner_id) != str(user["sub"]):
        raise HTTPException(status_code=403, detail="Not allowed")

    db.delete(task)
    db.commit()

    return {
        "success": True,
        "message": "Task deleted"
    }