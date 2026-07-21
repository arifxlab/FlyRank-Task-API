from sqlmodel import Session

from app.core.database import create_db_and_tables, engine
from app.db.seed import seed_database


def init_database() -> None:
    """Initialize the database and seed sample data."""

    create_db_and_tables()

    with Session(engine) as session:
        seed_database(session)
