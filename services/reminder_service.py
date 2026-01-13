"""Service layer for Reminder business logic."""

from datetime import datetime, timezone

from db.reminders_repository import RemindersRepository
from db.todos_repository import TodoRepository
from todo_dto import Reminder

from services.errors import (
    NotFoundError,
    PermissionDeniedError,
    ValidationError,
)


class ReminderService:
    """Service class for managing Reminder business logic."""

    def __init__(
        self,
        reminders_repo: RemindersRepository,
        todos_repo: TodoRepository,
    ) -> None:
        self._reminders_repo = reminders_repo
        self._todos_repo = todos_repo

    def create(
        self,
        user_id: int,
        todo_id: int,
        remind_at: datetime,
    ) -> Reminder:
        """Create a reminder for a todo."""

        if remind_at <= datetime.now(timezone.utc):
            raise ValidationError("Reminder time must be in the future")

        todo = self._todos_repo.get_by_id(todo_id, user_id)

        if not todo:
            raise NotFoundError("Todo not found")

        if todo.user_id != user_id:
            raise PermissionDeniedError("Cannot add reminder to foreign todo")

        reminder = Reminder(
            id=None,
            todo_id=todo_id,
            remind_at=remind_at,
            created_at=datetime.now(timezone.utc),
        )

        return self._reminders_repo.create(reminder)

    def list_for_user(self, user_id: int) -> list[Reminder]:
        """List all reminders belonging to a user."""
        return self._reminders_repo.list_for_user(user_id)

    def delete(self, reminder_id: int, user_id: int) -> None:
        """Soft delete a reminder after ownership verification."""

        # Ownership is enforced indirectly via list_for_user
        reminders = self._reminders_repo.list_for_user(user_id)

        if reminder_id not in {r.id for r in reminders}:
            raise NotFoundError("Reminder not found")

        self._reminders_repo.soft_delete(reminder_id)
