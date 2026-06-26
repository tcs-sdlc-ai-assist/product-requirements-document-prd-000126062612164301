"""Task CRUD router — all paths are relative to the prefix set in main.py."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query
from starlette.responses import Response
from sqlmodel import Session

from app.core.database import get_session
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.services.task_service import TaskService

router = APIRouter(tags=["Tasks"])

task_service = TaskService()


@router.post("/", status_code=201, response_model=TaskResponse)
def create_task(
    task_data: TaskCreate,
    session: Annotated[Session, Depends(get_session)],
) -> TaskResponse:
    """Create a new task."""
    return task_service.create_task(session, task_data)


@router.get("/", response_model=list[TaskResponse])
def list_tasks(
    session: Annotated[Session, Depends(get_session)],
    status: str | None = Query(default=None, description="Filter by completion status"),
    sort: str | None = Query(default=None, description="Sort field"),
    q: str | None = Query(default=None, description="Search query"),
) -> list[TaskResponse]:
    """Return tasks with optional filtering, sorting, and search."""
    return task_service.list_tasks(session, status=status, sort=sort, q=q)


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    session: Annotated[Session, Depends(get_session)],
) -> TaskResponse:
    """Return a single task by id."""
    return task_service.get_task(session, task_id)


@router.patch("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    session: Annotated[Session, Depends(get_session)],
) -> TaskResponse:
    """Partially update an existing task."""
    return task_service.update_task(session, task_id, task_data)


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    session: Annotated[Session, Depends(get_session)],
) -> Response:
    """Delete a task by id."""
    task_service.delete_task(session, task_id)
    return Response(status_code=204)
