from fastapi import APIRouter, Depends, HTTPException
from typing import List

from schemas.tasks_schemas import Task, TaskCreate
from services.tasks_service import TaskService
from dependencies import get_task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=Task)
def create_task(
    task: TaskCreate,
    service: TaskService = Depends(get_task_service)
):
    """
    Создание новой задачи.

        Args:
            task: новая задача.
        Returns:
            task(Task): объект новой задачи.
    """
    return service.create(task)


@router.get("/", response_model=List[Task])
def get_tasks(
    service: TaskService = Depends(get_task_service)
):
    """
    Получить все задачи.
    """
    return service.get_all()


@router.get("/{task_id}", response_model=Task)
def get_task(
    task_id: int,
    service: TaskService = Depends(get_task_service)
):
    """
    Получить задачу по id.
    """
    task = service.get_by_id(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task



@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    service: TaskService = Depends(get_task_service)
):
    """
    Удалить задачу по id.
    """
    success = service.delete(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Deleted"}