"""Application entry point."""

from db.connection import DatabaseConnection
from db.schema import SchemaManager
from db.users_repository import UserRepository
from db.todos_repository import TodoRepository
from db.reminders_repository import RemindersRepository

from services.auth_service import AuthService
from services.todo_service import TodoService
from services.reminder_service import ReminderService

from cli.menus import auth_menu, todo_menu


def run():
    """Run the entire application"""
    db = DatabaseConnection()
    SchemaManager(db).create_tables()

    users_repo = UserRepository(db)
    todos_repo = TodoRepository(db)
    reminders_repo = RemindersRepository(db)

    auth_service = AuthService(users_repo)
    todo_service = TodoService(todos_repo)
    reminder_service = ReminderService(reminders_repo, todos_repo)

    print("Welcome to Todo CLI")

    while True:
        user = auth_menu(auth_service)
        todo_menu(user, todo_service, reminder_service)


if __name__ == "__main__":
    run()
