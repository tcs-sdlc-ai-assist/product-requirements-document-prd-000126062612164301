"""Task model — the core entity of the TaskFlow API."""

import datetime as dt

from sqlmodel import Field, SQLModel


class Task(SQLModel, table=True):
    """A single task with optional notes, due date, priority, and completion flag."""

    __tablename__ = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    notes: str | None = Field(default=None)
    due_date: dt.date | None = Field(default=None)
    priority: int | None = Field(default=None)
    completed: bool = Field(default=False)
