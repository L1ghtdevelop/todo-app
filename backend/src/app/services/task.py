from fastapi import status
from fastapi.exceptions import HTTPException
from sqlalchemy.orm import Session

from app.repositories.task import TaskRepository
from app.schemes.task import TaskCreateScheme, TaskScheme, TaskUpdateScheme


class TaskServices:
    def __init__(self, db: Session) -> None:
        """Init task services."""
        self.db = db
        self.task_repository = TaskRepository(db)

    def get_tasks(self) -> list[TaskScheme]:
        """Return all task."""
        tasks = self.task_repository.get_all_tasks()
        return [TaskScheme.model_validate(task) for task in tasks]

    def create_task(self, request: TaskCreateScheme) -> TaskScheme:
        """Create task from request."""
        new_task = self.task_repository.create_task(request.title)
        if new_task is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        self.db.commit()
        return TaskScheme.model_validate(new_task)

    def update_task(self, task_id: str, request: TaskUpdateScheme) -> TaskScheme:
        """Update task from id."""
        task_for_update = self.task_repository.get_by_id_task(task_id)
        if request.title is not None:
            task_for_update.title = request.title
        if request.completed is not None:
            task_for_update.completed = request.completed
        self.db.commit()
        return TaskScheme.model_validate(task_for_update)

    def delete_task(self, task_id: str) -> None:
        """Delete task from id."""
        task_for_delete = self.task_repository.get_by_id_task(task_id)
        self.task_repository.delete_task(task_for_delete)
        self.db.commit()
