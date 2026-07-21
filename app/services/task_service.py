from app.core.exceptions import (
    TaskNotFoundException,
    TaskValidationException,
)
from app.models.task import Task
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskUpdate


class TaskService:
    def __init__(self, repository: TaskRepository):
        self.repository = repository

    def get_tasks(
        self,
        search: str | None = None,
        done: bool | None = None,
        sort: str | None = None,
    ) -> list[Task]:
        return self.repository.get_all(search, done, sort)

    def get_task(self, task_id: int) -> Task:
        task = self.repository.get_by_id(task_id)

        if task is None:
            raise TaskNotFoundException("Task not found")

        return task

    def create_task(self, task_data: TaskCreate) -> Task:
        title = task_data.title.strip()

        if not title:
            raise TaskValidationException("Title cannot be empty")

        task_data.title = title

        return self.repository.create(task_data)

    def update_task(self, task_id: int, task_data: TaskUpdate) -> Task:
        if task_data.title is not None:
            task_data.title = task_data.title.strip()

            if not task_data.title:
                raise TaskValidationException("Title cannot be empty")

        task = self.repository.update(task_id, task_data)

        if task is None:
            raise TaskNotFoundException("Task not found")

        return task

    def delete_task(self, task_id: int):
        deleted = self.repository.delete(task_id)

        if not deleted:
            raise TaskNotFoundException("Task not found")

    def get_stats(self):
        return self.repository.get_stats()
