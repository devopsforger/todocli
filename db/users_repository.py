"""Repository module for managing User entities in the database."""

from sqlite3 import Row
from datetime import datetime, timezone

from db.connection import DatabaseConnection
from todo_dto import User


class UserRepository:
    """Repository class for managing User entities in the database."""

    def __init__(self, db: DatabaseConnection) -> None:
        """Initialize the UserRepository with a database connection.

        Args:
            db (DatabaseConnection): The database connection manager.
        """
        self._db = db

    def create(self, user: User) -> User:
        """Create a new user in the database.

        Args:
            user (User): The User DTO containing user details.

        Returns:
            int: The ID of the newly created user.
        """

        cursor = self._db.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO users (username, password_hash, created_at)
                VALUES (?, ?, ?);
                """,
                (user.username, user.password_hash, user.created_at),
            )
            self._db.commit()
            user.id = cursor.lastrowid
            return user
        except Exception:
            self._db.rollback()
            raise

    def get_by_id(self, user_id: int) -> User | None:
        """Retrieve a user by their ID.

        Args:
            user_id (int): The ID of the user to retrieve.

        Returns:
            User | None: The User DTO if found, otherwise None.
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            SELECT id, username, password_hash, created_at, updated_at
            FROM users
            WHERE id = ? AND deleted_at IS NULL;
            """,
            (user_id,),
        )
        row = cursor.fetchone()

        return self._row_to_user(row) if row else None

    def get_by_username(self, username: str) -> User | None:
        """Retrieve a user by their username.

        Args:
            username (str): The username of the user to retrieve.

        Returns:
            User | None: The User DTO if found, otherwise None.
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            SELECT id, username, password_hash, created_at, updated_at
            FROM users
            WHERE username = ? AND deleted_at IS NULL;
            """,
            (username,),
        )
        row = cursor.fetchone()

        return self._row_to_user(row) if row else None

    def list_all(self) -> list[User]:
        """Retrieve all users from the database.

        Returns:
            list[User]: A list of User DTOs.
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            SELECT id, username, password_hash, created_at, updated_at
            FROM users
            WHERE deleted_at IS NULL;
            """
        )
        rows = cursor.fetchall()

        return [self._row_to_user(row) for row in rows]

    def soft_delete(self, user_id: int) -> None:
        """Soft delete a user by setting the deleted_at timestamp.

        Args:
            user_id (int): The ID of the user to soft delete.
        """

        cursor = self._db.cursor()

        try:
            cursor.execute(
                """
                UPDATE users
                SET deleted_at = ?
                WHERE id = ? AND deleted_at IS NULL;
                """,
                (datetime.now(timezone.utc), user_id),
            )
            self._db.commit()
        except Exception:
            self._db.rollback()
            raise

    @staticmethod
    def _row_to_user(row: Row) -> User:
        """Convert a database row to a User DTO.

        Args:
            row (Row): The database row.

        Returns:
            User: The User DTO.
        """

        return User(
            id=row["id"],
            username=row["username"],
            password_hash=row["password_hash"],
            created_at=datetime.fromisoformat(row["created_at"]),
            updated_at=datetime.fromisoformat(row["updated_at"])
            if row["updated_at"]
            else None,
        )
