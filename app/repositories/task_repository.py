"""Repository layer for Task CRUD operations."""

import logging

from sqlalchemy import func
from sqlmodel import Session, select

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

logger = logging.getLogger(__name__)


class TaskRepository:
    """Encapsulates all database access for the Task entity."""

    def create(self, session: Session, task_data: TaskCreate) -> Task:
        """Persist a new task and return the refreshed instance."""
        task = Task(**task_data.model_dump())
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    def get_by_id(self, session: Session, task_id: int) -> Task | None:
        """Return a single task by primary key, or ``None``."""
        return session.get(Task, task_id)

    def get_all(
        self,
        session: Session,
        status: str | None = None,
        sort: str | None = None,
        q: str | None = None,
    ) -> list[Task]:
        """Return tasks with optional filtering, search, and sorting.

        Parameters
        ----------
        session:
            Active SQLModel session.
        status:
            ``"completed"`` or ``"incomplete"`` to filter by completion flag.
        sort:
            Column to sort by.  Prefix with ``-`` for descending.
            Supported values: ``due_date``, ``priority``, ``-due_date``,
            ``-priority``.  Defaults to ``Task.id`` ascending.
        q:
            Case-insensitive substring search across ``title`` and ``notes``.
        """
        statement = select(Task)

        # --- status filter ---
        if status == "completed":
            statement = statement.where(Task.completed == True)  # noqa: E712
        elif status == "incomplete":
            statement = statement.where(Task.completed == False)  # noqa: E712

        # --- text search (case-insensitive LIKE) ---
        if q:
            pattern = f"%{q.lower()}%"
            statement = statement.where(
                func.lower(Task.title).contains(pattern)
                | func.lower(Task.notes).contains(pattern)
            )

        # --- sorting ---
        if sort == "due_date":
            statement = statement.order_by(Task.due_date.asc().nulls_last())  # type: ignore[union-attr]
        elif sort == "-due_date":
            statement = statement.order_by(Task.due_date.desc().nulls_last())  # type: ignore[union-attr]
        elif sort == "priority":
            statement = statement.order_by(Task.priority.asc().nulls_last())  # type: ignore[union-attr]
        elif sort == "-priority":
            statement = statement.order_by(Task.priority.desc().nulls_last())  # type: ignore[union-attr]
        else:
            statement = statement.order_by(Task.id)

        results = session.exec(statement)
        return list(results.all())

    def update(
        self, session: Session, task_id: int, task_data: TaskUpdate
    ) -> Task | None:
        """Apply a partial update to an existing task.

        Returns the refreshed task, or ``None`` if the id was not found.
        """
        task = session.get(Task, task_id)
        if task is None:
            return None

        update_fields = task_data.model_dump(exclude_unset=True)
        for field, value in update_fields.items():
            setattr(task, field, value)

        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    def delete(self, session: Session, task_id: int) -> bool:
        """Delete a task by id.  Returns ``True`` on success, ``False`` if not found."""
        task = session.get(Task, task_id)
        if task is None:
            return False

        session.delete(task)
        session.commit()
        return True
