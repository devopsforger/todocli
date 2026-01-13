"""CLI menus."""

from getpass import getpass

from services.auth_service import AuthenticationError
from services.errors import ValidationError, NotFoundError, PermissionDeniedError

from cli.prompts import (
    prompt_str,
    prompt_int,
    prompt_datetime,
    prompt_status,
    prompt_menu_choice,
)


def auth_menu(auth_service):
    """display the auth menu"""
    while True:
        print("\n=== Authentication ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = prompt_menu_choice("> ", valid_choices=["1", "2", "3"])
        if choice is None:
            print("Operation cancelled")
            continue

        try:
            if choice == "1":
                username = input("Username (blank to cancel): ").strip()
                if username:
                    password = getpass("Password: ").strip()
                    return auth_service.register(username, password)
                else:
                    print(
                        "Operation cancelled. You must provide a correct username and password"
                    )
                    continue

            if choice == "2":
                username = input("Username (blank to cancel): ").strip()
                if username:
                    password = getpass("Password: ").strip()
                    return auth_service.login(username, password)
                else:
                    print(
                        "Operation cancelled. You must provide a correct username and password"
                    )
                    continue

            if choice == "3":
                raise SystemExit

            print("Invalid choice")

        except (ValueError, AuthenticationError) as e:
            print(f"Error: {e}")


def todo_menu(user, todo_service, reminder_service):
    """display the todo menu"""
    while True:
        print(f"\n=== Todo Menu ({user.username}) ===")
        print("1. Create todo")
        print("2. List todos")
        print("3. Update todo status")
        print("4. Delete todo")
        print("5. Add reminder")
        print("6. List reminders")
        print("7. Delete reminder")
        print("8. Logout")

        choice = prompt_menu_choice("> ", max_option=8)
        if choice is None:
            print("Cancelled, returning to menu")
            continue

        try:
            if choice == "1":
                title = prompt_str("Title")
                if title is None:
                    print("Operation cancelled")
                    continue
                description = input("Description: ").strip()
                due_date = prompt_datetime("Due date")
                todo_service.create(user.id, title, description, due_date)
                print("Todo created")

            elif choice == "2":
                for t in todo_service.list_for_user(user.id):
                    print(f"[{t.id}] {t.title} ({t.status})")

            elif choice == "3":  # Update todo status
                todo_id = prompt_int("Todo ID")
                if todo_id is None:
                    print("Operation cancelled")
                    continue
                status = prompt_status()
                if status is None:
                    print("Update cancelled, returning to menu")
                    continue  # goes back to menu
                todo_service.update_status(todo_id, user.id, status)
                print("Todo status updated")

            elif choice == "4":
                todo_id = prompt_int("Todo ID")
                if todo_id is None:
                    print("Operation cancelled")
                    continue
                todo_service.delete(todo_id, user.id)

            elif choice == "5":
                todo_id = prompt_int("Todo ID")
                if todo_id is None:
                    print("Operation cancelled")
                    continue
                remind_at = prompt_datetime("Remind at")
                reminder_service.create(user.id, todo_id, remind_at)

            elif choice == "6":
                for r in reminder_service.list_for_user(user.id):
                    todo = todo_service.get(r.todo_id, user.id)
                    print(f"[{r.id}] Todo: {todo.title} at {r.remind_at}")

            elif choice == "7":
                reminder_id = prompt_int("Reminder ID to delete")
                if reminder_id is None:
                    print("Operation cancelled")
                    continue
                try:
                    reminder_service.delete(reminder_id, user.id)
                    print("Reminder deleted")
                except NotFoundError:
                    print("Reminder not found or you don't have permission")

            elif choice == "8":
                return

            else:
                print("Invalid choice")

        except (ValidationError, NotFoundError, PermissionDeniedError) as e:
            print(f"Error: {e}")
        except ValueError:
            print("Invalid input")
