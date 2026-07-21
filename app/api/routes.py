from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlmodel import Session

from app.core.database import get_session
from app.core.exceptions import (
    TaskNotFoundException,
    TaskValidationException,
)
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["Tasks"])


def get_task_service(
    session: Session = Depends(get_session),
) -> TaskService:
    return TaskService(TaskRepository(session))


@router.get("/", response_model=list[TaskRead])
def get_tasks(
    search: str | None = Query(default=None),
    done: bool | None = Query(default=None),
    sort: str | None = Query(default=None),
    service: TaskService = Depends(get_task_service),
):
    return service.get_tasks(search, done, sort)


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    task_id: int,
    service: TaskService = Depends(get_task_service),
):
    try:
        return service.get_task(task_id)
    except TaskNotFoundException as e:
        raise HTTPException(404, str(e))


@router.post("/", response_model=TaskRead, status_code=201)
def create_task(
    task: TaskCreate,
    service: TaskService = Depends(get_task_service),
):
    try:
        return service.create_task(task)
    except TaskValidationException as e:
        raise HTTPException(400, str(e))


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    task: TaskUpdate,
    service: TaskService = Depends(get_task_service),
):
    try:
        return service.update_task(task_id, task)
    except TaskNotFoundException as e:
        raise HTTPException(404, str(e))
    except TaskValidationException as e:
        raise HTTPException(400, str(e))


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    service: TaskService = Depends(get_task_service),
):
    try:
        service.delete_task(task_id)
        return Response(status_code=204)
    except TaskNotFoundException as e:
        raise HTTPException(404, str(e))


@router.get("/stats/summary")
def stats(
    service: TaskService = Depends(get_task_service),
):
    return service.get_stats()
