"""CLI input helpers."""

from datetime import datetime, timezone


def prompt_str(label: str) -> str | None:
    """Prompt the user to enter a string"""

    value = input(f"{label} (blank to cancel): ").strip()
    if not value:
        return None
    return value


def prompt_int(label: str) -> int | None:
    """Prompt for integer. Blank input returns None (abort)."""

    while True:
        value = input(f"{label} (blank to cancel): ").strip()
        if not value:
            return None
        try:
            return int(value)
        except ValueError:
            print(f"Invalid number: '{value}', please enter an integer.")


def prompt_datetime(label: str) -> datetime | None:
    """Prompt the user to enter a date and return a UTC-aware datetime."""
    value = input(f"{label} (YYYY-MM-DD HH:MM, blank to skip): ").strip()
    if not value:
        return None

    dt = datetime.fromisoformat(value)

    # Correctly assign the new datetime with tzinfo
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)

    return dt


def prompt_status() -> str | None:
    """
    Ask the user for a todo status.
    Returns None if the user wants to cancel.
    """
    while True:
        value = input("Status (pending/in_progress/done, blank to cancel): ").strip()
        if not value:
            return None  # user cancelled this operation
        if value in {"pending", "in_progress", "done"}:
            return value
        print("Invalid input, try again.")


def prompt_menu_choice(
    label: str, valid_choices: list[str] | None = None, max_option: int | None = None
) -> str | None:
    """
    Prompt the user to choose a menu option.

    Args:
        label: The input prompt string.
        valid_choices: Explicit list of valid choices. If None, all numbers 1..max_option are valid.
        max_option: Maximum option number (used if valid_choices is None).

    Returns:
        str | None: The chosen option, or None if blank input.
    """
    if valid_choices is None:
        if max_option is None:
            raise ValueError("Either valid_choices or max_option must be provided")
        valid_choices = [str(i) for i in range(1, max_option + 1)]

    while True:
        value = input(
            f"{label} (choose {', '.join(valid_choices)}, blank to cancel): "
        ).strip()
        if not value:
            return None
        if value in valid_choices:
            return value
        print(
            f"Invalid input: '{value}', please choose from {', '.join(valid_choices)}."
        )
