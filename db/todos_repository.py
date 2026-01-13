"""Repository module for managing Todo entities in the database"""

from sqlite3 import Row
from datetime import datetime, timezone

from db.connection import DatabaseConnection
from todo_dto import Todo


class TodoRepository:
    """Repository class for managing Todo entities in the database."""

    def __init__(self, db: DatabaseConnection) -> None:
        """Initialize the TodoRepository with a database connection.

        Args:
            db (DatabaseConnection): The database connection manager.
        """
        self._db = db

    def create(self, todo: Todo) -> Todo:
        """Create a new todo in the database.

        Args:
            todo (Todo): The Todo DTO containing todo details.

        Returns:
            Todo: The created Todo DTO.
        """
        cursor = self._db.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO todos (
                    user_id, title, description, status, created_at, due_date
                )
                VALUES (?, ?, ?, ?, ?, ?)
                    """,
                (
                    todo.user_id,
                    todo.title,
                    todo.description,
                    todo.status,
                    todo.created_at,
                    todo.due_date,
                ),
            )
            self._db.commit()
            todo.id = cursor.lastrowid
            return todo
        except Exception:
            self._db.rollback()
            raise

    def get_by_id(self, todo_id: int, user_id: int) -> Todo | None:
        """Retrieve a users todo by the ID

        Args:
            todo_id(int): the ID of the todo
            user_id(int): the ID of the user

        Returns:
            Todo | None: The Todo DTO if found, otherwise None.
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            SELECT id, user_id, title, description, status, created_at, updated_at, due_date 
            FROM todos
            WHERE id = ? AND user_id = ? AND deleted_at IS NULL
            """,
            (todo_id, user_id),
        )
        row = cursor.fetchone()
        return self._row_to_todo(row) if row else None

    def list_for_user(self, user_id: int) -> list[Todo]:
        """Retrieve all users from the database

        Returns:
            list[Todo]: A list of Reminder DTOs.
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            SELECT id, user_id, title, description, status, created_at, updated_at, due_date 
            FROM todos
            WHERE user_id = ? AND deleted_at IS NULL
            ORDER BY created_at DESC
            """,
            (user_id,),
        )

        return [self._row_to_todo(row) for row in cursor.fetchall()]

    def update_status(self, todo_id: int, user_id: int, status: str) -> None:
        """Update the status of a todo

        Args:
            todo_id(int): The ID of the todo to update
            user_id(int): The ID of the user that owns the todo
            status(str): The status to update the todo to

        Returns:
            None
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            UPDATE todos
            SET status = ?, updated_at = ?
            WHERE id = ? AND user_id = ?
            """,
            (status, datetime.now(timezone.utc), todo_id, user_id),
        )
        self._db.commit()

    def soft_delete(self, todo_id: int, user_id: int) -> None:
        """Delete a given user's todo

        Args:
            todo_id(int): The ID of the todo to delete
            user_id(int): The ID of the user that owns the todo

        Returns:
            None
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            UPDATE todos
            SET deleted_at = ?
            WHERE id = ? AND  user_id = ?
            """,
            (datetime.now(timezone.utc), todo_id, user_id),
        )
        self._db.commit()

    @staticmethod
    def _row_to_todo(row: Row) -> Todo:
        """Convert a database row to Todo DTO

        Args:
            row(Row): The database row.
        Returns:
            Todo: the Todo DTO
        """

        return Todo(
            id=row["id"],
            user_id=row["user_id"],
            title=row["title"],
            description=row["description"],
            status=row["status"],
            created_at=row["created_at"],
            due_date=row["due_date"],
            updated_at=row["updated_at"],
        )
