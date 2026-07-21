from sqlmodel import Session, func, select

from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


class TaskRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(
        self,
        search: str | None = None,
        done: bool | None = None,
        sort: str | None = None,
    ) -> list[Task]:
        statement = select(Task)

        if search:
            statement = statement.where(Task.title.contains(search))

        if done is not None:
            statement = statement.where(Task.done == done)

        if sort == "title":
            statement = statement.order_by(Task.title)
        elif sort == "id":
            statement = statement.order_by(Task.id)

        return list(self.session.exec(statement).all())

    def get_by_id(self, task_id: int) -> Task | None:
        return self.session.get(Task, task_id)

    def create(self, task_data: TaskCreate) -> Task:
        task = Task(
            title=task_data.title,
            done=False,
        )

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        return task

    def update(self, task_id: int, task_data: TaskUpdate) -> Task | None:
        task = self.get_by_id(task_id)

        if task is None:
            return None

        if task_data.title is not None:
            task.title = task_data.title

        if task_data.done is not None:
            task.done = task_data.done

        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        return task

    def delete(self, task_id: int) -> bool:
        task = self.get_by_id(task_id)

        if task is None:
            return False

        self.session.delete(task)
        self.session.commit()

        return True

    def get_stats(self) -> dict:
        total = self.session.exec(select(func.count(Task.id))).one()

        completed = self.session.exec(
            select(func.count(Task.id)).where(Task.done.is_(True))
        ).one()

        return {
            "total_tasks": total,
            "completed_tasks": completed,
            "pending_tasks": total - completed,
        }
