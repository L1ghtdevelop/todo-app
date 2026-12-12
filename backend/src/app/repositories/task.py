from collections.abc import Sequence

from fastapi import status
from fastapi.exceptions import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.task import TaskORM


class TaskRepository:
    def __init__(self, db: Session) -> None:
        """Init TaksRepository."""
        self.db = db

    def get_all_tasks(self) -> Sequence[TaskORM]:
        """Return all tasks from db."""
        return self.db.scalars(select(TaskORM)).all()

    def get_by_id_task(self, task_id: str) -> TaskORM:
        """Return task by id."""
        task = self.db.get(TaskORM, task_id)
        if task is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND)
        return task

    def create_task(self, title: str) -> TaskORM:
        """Create a new task."""
        new_task: TaskORM = TaskORM(title=title, completed=False)
        self.db.add(new_task)
        return new_task

    def delete_task(self, task_orm: TaskORM) -> None:
        """Delete task from database."""
        self.db.delete(task_orm)
