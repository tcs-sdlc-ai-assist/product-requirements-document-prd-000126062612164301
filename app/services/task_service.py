"""Service layer for Task business logic."""

import logging

from fastapi import HTTPException
from sqlmodel import Session

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from app.repositories.task_repository import TaskRepository

logger = logging.getLogger(__name__)


class TaskService:
    """Thin service that delegates persistence to :class:`TaskRepository`
    and raises HTTP-friendly errors when entities are missing."""

    def __init__(self) -> None:
        self.repository = TaskRepository()

    def create_task(self, session: Session, task_data: TaskCreate) -> Task:
        """Create and persist a new task."""
        return self.repository.create(session, task_data)

    def get_task(self, session: Session, task_id: int) -> Task:
        """Return a task by id or raise 404."""
        task = self.repository.get_by_id(session, task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    def list_tasks(
        self,
        session: Session,
        status: str | None = None,
        sort: str | None = None,
        q: str | None = None,
    ) -> list[Task]:
        """Return tasks with optional filtering, sorting, and search."""
        return self.repository.get_all(session, status=status, sort=sort, q=q)

    def update_task(
        self, session: Session, task_id: int, task_data: TaskUpdate
    ) -> Task:
        """Apply a partial update or raise 404 if the task does not exist."""
        task = self.repository.update(session, task_id, task_data)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    def delete_task(self, session: Session, task_id: int) -> None:
        """Delete a task by id or raise 404 if not found."""
        deleted = self.repository.delete(session, task_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Task not found")
