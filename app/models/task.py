from typing import Optional

from sqlmodel import Field, SQLModel


class Task(SQLModel, table=True):
    """Database model for a task."""

    __tablename__ = "tasks"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True, max_length=255)
    done: bool = Field(default=False)
