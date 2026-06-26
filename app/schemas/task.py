"""Pydantic v2 request / response schemas for Task resources."""

import datetime as dt

from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    """Schema for creating a new task."""

    title: str = Field(..., min_length=1, description="Title of the task")
    notes: str | None = Field(default=None, description="Optional notes for the task")
    due_date: dt.date | None = Field(default=None, description="Optional due date")
    priority: int | None = Field(default=None, description="Optional priority level")
    completed: bool = Field(default=False, description="Whether the task is completed")


class TaskUpdate(BaseModel):
    """Schema for partially updating an existing task (PATCH)."""

    title: str | None = Field(default=None, min_length=1, description="Title of the task")
    notes: str | None = Field(default=None, description="Optional notes for the task")
    due_date: dt.date | None = Field(default=None, description="Optional due date")
    priority: int | None = Field(default=None, description="Optional priority level")
    completed: bool | None = Field(default=None, description="Whether the task is completed")


class TaskResponse(BaseModel):
    """Schema returned to clients for a single task."""

    id: int
    title: str
    notes: str | None = None
    due_date: dt.date | None = None
    priority: int | None = None
    completed: bool

    model_config = ConfigDict(from_attributes=True)
