"""Authentication service class file"""

from datetime import datetime, timezone

import bcrypt

from db.users_repository import UserRepository
from todo_dto import User


class AuthenticationError(Exception):
    """Raised when authentication fails."""


class AuthService:
    """Service class for authentication"""

    def __init__(self, users_repo: UserRepository) -> None:
        self._users_repo = users_repo

    def register(self, username: str, password: str) -> User:
        """
        Register a new user with a hashed password.
        Raises ValueError if the username already exists.
        """

        existing_user = self._users_repo.get_by_username(username)
        if existing_user:
            raise ValueError("Username already exists")

        password_hash = self._hash_password(password)

        user = User(
            id=None,
            username=username,
            password_hash=password_hash,
            created_at=datetime.now(timezone.utc),
        )

        return self._users_repo.create(user)

    def login(self, username: str, password: str) -> User:
        """
        Authenticate a user.
        Raises AuthenticationError if credentials are invalid.
        """

        user = self._users_repo.get_by_username(username)
        if not user:
            raise AuthenticationError("Invalid username or password")

        if not self._verify_password(password, user.password_hash):
            raise AuthenticationError("Invalid username or password")

        return user

    @staticmethod
    def _hash_password(password: str) -> str:
        """
        Hash a password using bcrypt.
        """

        password_bytes = password.encode("utf-8")
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password_bytes, salt)
        return hashed.decode("utf-8")

    @staticmethod
    def _verify_password(password: str, password_hash: str) -> bool:
        """
        Verify a password against a stored hash.
        """

        return bcrypt.checkpw(
            password.encode("utf-8"),
            password_hash.encode("utf-8"),
        )
