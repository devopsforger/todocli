"""Module to handle database connections."""

import sqlite3
from sqlite3 import Connection


class DatabaseConnection:
    """Class to manage a single SQLite database connections."""

    def __init__(self, db_path: str = "todo.db") -> None:
        """Initialize the DatabaseConnection with the given database path.

        Args:
            db_path (str): The file path to the SQLite database.
        """
        self._db_path = db_path
        self._conn: Connection | None = None

    def connect(self) -> Connection:
        """
        Establish and return a database connection.
        Enables foreign key encforcement.

        Returns:
            Connection: The SQLite database connection object.
        """
        if self._conn is None:
            self._conn = sqlite3.connect(self._db_path)
            self._conn.row_factory = sqlite3.Row
            self._enable_foreign_keys()
        return self._conn

    def _enable_foreign_keys(self) -> None:
        """Enable foreign key enforcement for the SQLite database connection."""

        assert self._conn is not None
        self._conn.execute("PRAGMA foreign_keys = ON;")

    def cursor(self) -> sqlite3.Cursor:
        """
        Get a cursor from the database connection.

        Returns:
            sqlite3.Cursor: A cursor object for executing SQL commands.
        """
        conn = self.connect()
        return conn.cursor()

    def commit(self) -> None:
        """Commit the current transaction."""

        if self._conn:
            self._conn.commit()

    def rollback(self) -> None:
        """Rollback the current transaction."""

        if self._conn:
            self._conn.rollback()

    def close(self) -> None:
        """Close the database connection."""
        if self._conn:
            self._conn.close()
            self._conn = None
