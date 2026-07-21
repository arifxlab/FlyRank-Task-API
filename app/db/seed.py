from sqlmodel import Session, select

from app.models.task import Task


def seed_database(session: Session) -> None:
    """Seed the database with sample tasks if empty."""

    existing_tasks = session.exec(select(Task)).first()

    if existing_tasks:
        return

    tasks = [
        Task(title="Learn FastAPI", done=False),
        Task(title="Connect SQLite Database", done=False),
        Task(title="Complete FlyRank Assignment", done=False),
    ]

    session.add_all(tasks)
    session.commit()
