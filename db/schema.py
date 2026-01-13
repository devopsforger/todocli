"""Module to manage the database schema."""

from db.connection import DatabaseConnection


class SchemaManager:
    """Class to manage the database schema."""

    def __init__(self, db: DatabaseConnection) -> None:
        """Initialize the SchemaManager with a DatabaseConnection instance.

        Args:
            db (DatabaseConnection): The database connection manager.
        """
        self._db = db

    def create_tables(self) -> None:
        """Create all database tables if they do not exist."""

        conn = self._db.connect()
        cursor = conn.cursor()

        try:
            cursor.execute(self._users_table())
            cursor.execute(self._todos_table())
            cursor.execute(self._reminders_table())
            self._db.commit()
        except Exception:
            self._db.rollback()
            raise

    @staticmethod
    def _users_table() -> str:
        """Return the SQL statement to create the users table."""

        return """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at DATETIME NOT NULL,
            updated_at DATETIME,
            deleted_at DATETIME
        );
        """

    @staticmethod
    def _todos_table() -> str:
        """Return the SQL statement to create the todos table."""

        return """
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT NOT NULL CHECK (status IN ('pending', 'in_progress', 'done')),
            start_date DATETIME,
            due_date DATETIME,
            created_at DATETIME NOT NULL,
            updated_at DATETIME,
            deleted_at DATETIME,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        """

    @staticmethod
    def _reminders_table() -> str:
        """Return the SQL statement to create the reminders table."""

        return """
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY,
            todo_id INTEGER NOT NULL,
            remind_at DATETIME NOT NULL,
            created_at DATETIME NOT NULL,
            updated_at DATETIME,
            deleted_at DATETIME,
            FOREIGN KEY (todo_id) REFERENCES todos(id) ON DELETE CASCADE
        );
        """
