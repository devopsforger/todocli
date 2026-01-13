"""Service layer for Todo business logic."""

from datetime import datetime, timezone

from db.todos_repository import TodoRepository
from todo_dto import Todo

from services.errors import (
    NotFoundError,
    PermissionDeniedError,
    ValidationError,
)


class TodoService:
    """Service class for managing Todo business logic."""

    VALID_STATUSES = {"pending", "in_progress", "done"}

    def __init__(self, todo_repo: TodoRepository) -> None:
        self._todo_repo = todo_repo

    def create(
        self,
        user_id: int,
        title: str,
        description: str | None = None,
        due_date: datetime | None = None,
    ) -> Todo:
        """Create a new todo for a user."""

        if not title.strip():
            raise ValidationError("Todo title cannot be empty")

        if due_date and due_date < datetime.now(timezone.utc):
            raise ValidationError("Due date cannot be in the past")

        if due_date and due_date.tzinfo is None:
            raise ValidationError("Due date must be timezone-aware")

        todo = Todo(
            id=None,
            user_id=user_id,
            title=title,
            description=description,
            status="pending",
            created_at=datetime.now(timezone.utc),
            due_date=due_date,
        )

        return self._todo_repo.create(todo)

    def list_for_user(self, user_id: int) -> list[Todo]:
        """List all todos belonging to a user."""
        return self._todo_repo.list_for_user(user_id)

    def get(self, todo_id: int, user_id: int) -> Todo:
        """Retrieve a todo owned by the user."""

        todo = self._todo_repo.get_by_id(todo_id, user_id)
        if not todo:
            raise NotFoundError("Todo not found")

        if todo.user_id != user_id:
            raise PermissionDeniedError("Access denied")

        return todo

    def update_status(
        self,
        todo_id: int,
        user_id: int,
        status: str,
    ) -> None:
        """Update the status of a todo."""

        if status not in self.VALID_STATUSES:
            raise ValidationError(f"Invalid status: {status}")

        todo = self.get(todo_id, user_id)

        if todo.status == "done":
            raise ValidationError("Completed todos cannot be updated")

        self._todo_repo.update_status(todo_id, user_id, status)

    def delete(self, todo_id: int, user_id: int) -> None:
        """Soft delete a todo."""

        # Ensures ownership and existence
        self.get(todo_id, user_id)

        self._todo_repo.soft_delete(todo_id, user_id)
