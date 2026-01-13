"""Repository module for managing the Reminder entities in the database"""

from sqlite3 import Row
from datetime import datetime, timezone
from db.connection import DatabaseConnection
from todo_dto import Reminder


class RemindersRepository:
    """Repository class for managing Reminder entities in the database."""

    def __init__(self, db: DatabaseConnection) -> None:
        """Initialise the RemindersRepository with a database connection."""
        self._db = db

    def create(self, reminder: Reminder) -> Reminder:
        """Create a new reminder in the database

        Args:
            reminder(Reminder): the Reminder DTO containing reminder details

        Returns:
            int: The ID of the newly created Reminder
        """
        cursor = self._db.cursor()
        try:
            cursor.execute(
                """
                INSERT INTO reminders (todo_id, remind_at, created_at)
                VALUES (?, ?, ?)
                """,
                (reminder.todo_id, reminder.remind_at, reminder.created_at),
            )
            self._db.commit()
            reminder.id = cursor.lastrowid

            return reminder
        except Exception:
            self._db.rollback()
            raise

    def list_for_user(self, user_id: int) -> list[Reminder]:
        """Retrieve all users from the database

        Returns:
            list[Reminder]: A list of Reminder DTOs.
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            SELECT r.*
            FROM reminders r
            JOIN todos t ON t.id = r.todo_id
            WHERE t.user_id = ?
                AND r.deleted_at IS NULL
                AND t.deleted_at IS NULL
            ORDER BY r.remind_at
            """,
            (user_id,),
        )
        return [self._row_to_reminder(row) for row in cursor.fetchall()]

    def soft_delete(self, reminder_id: int) -> None:
        """Delete a given todos's reminder

        Args:
            reminder_id(int): The ID of the reminder to delete
        Returns:
            None
        """

        cursor = self._db.cursor()
        cursor.execute(
            """
            UPDATE reminders
            SET deleted_at = ?
            WHERE id = ?
            """,
            (datetime.now(timezone.utc), reminder_id),
        )
        self._db.commit()

    @staticmethod
    def _row_to_reminder(row: Row) -> Reminder:
        return Reminder(
            id=row["id"],
            todo_id=row["todo_id"],
            remind_at=row["remind_at"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )
