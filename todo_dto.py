"""Data Transfer Objects (DTOs) for User, Todo, and Reminder entities."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    """Data Transfer Object for User entity."""

    id: int | None
    username: str
    password_hash: str
    created_at: datetime
    updated_at: datetime | None = None


@dataclass
class Todo:
    """Data Transfer Object for Todo entity."""

    id: int | None
    user_id: int
    title: str
    description: str | None
    status: str
    created_at: datetime
    due_date: datetime | None = None
    updated_at: datetime | None = None


@dataclass
class Reminder:
    """Data Transfer Object for Reminder entity."""

    id: int | None
    todo_id: int
    remind_at: datetime
    created_at: datetime
    updated_at: datetime | None = None
