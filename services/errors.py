"""file for error classes"""


class NotFoundError(Exception):
    """Raised when an entity is not found."""


class PermissionDeniedError(Exception):
    """Raised when a user tries to access forbidden resources."""


class ValidationError(Exception):
    """Raised when business rules are violated."""
