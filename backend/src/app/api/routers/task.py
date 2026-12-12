from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.api.dependecies import get_task_services
from app.schemes.task import TaskCreateScheme, TaskScheme, TaskUpdateScheme
from app.services.task import TaskServices

router_task = APIRouter(prefix="/tasks")

Task_Service = Annotated[TaskServices, Depends(get_task_services)]

@router_task.get("")
def read_tasks(task_service: Task_Service) -> list[TaskScheme]:
    """Get tasks from tasks."""
    return task_service.get_tasks()

@router_task.post("", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateScheme, task_service: Task_Service) -> TaskScheme:
    """Create task."""
    return task_service.create_task(payload)

@router_task.patch("/{task_id}")
def update_task(
    task_id: str,
    payload: TaskUpdateScheme,
    task_service: Task_Service,
) -> TaskScheme:
    """Update task from request."""
    return task_service.update_task(task_id, payload)

@router_task.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str, task_service: Task_Service) -> None:
    """Delete task from request."""
    return task_service.delete_task(task_id)
