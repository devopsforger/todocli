# Todo CLI

A simple, user‑friendly **command‑line todo application** written in Python.
Supports multiple users, todo management, reminders, and safe CLI interaction.

This README covers installation with **uv**, usage, database design, input handling, and example flows.

---

## Features

- **User Authentication**

  - Register with hashed password (bcrypt)
  - Login existing users

- **Todo Management**

  - Create todos with optional due dates
  - List, update status, and soft‑delete todos

- **Reminders**

  - Add reminders to a todo
  - List and delete reminders

- **Robust CLI**

  - Safe input handling, cancelable operations
  - UTC‑aware datetime processing
  - Ownership enforcement

---

## Requirements

- Python **3.12+**
- `uv` package manager (your configured environment)
- `bcrypt` for password hashing

---

## Installation & Setup (using uv)

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/todo-cli.git
cd todo-cli
```

2. **Activate your uv environment**

This assumes you’ve already configured `uv` as your environment/package manager.

```bash
uv activate
```

3. **Install dependencies**

```bash
uv install bcrypt
```

If your `uv` workflow creates a lock file automatically, you may instead do:

```bash
uv sync
```

or

```bash
uv install --dev
```

depending on your `uv` configuration.

> If `uv.lock` exists, your environment can be restored with just `uv install`.

---

## Running the Application

Once the environment is active and dependencies are installed:

```bash
python -m cli.app
```

This will:

- Create `todo.db` in the project root (if missing)
- Create necessary tables
- Start the CLI interaction

---

## Quick Start Example

```text
Welcome to Todo CLI

=== Authentication ===
1. Register
2. Login
3. Exit
> 1
Username (blank to cancel): alice
Password: *****

=== Todo Menu (alice) ===
1. Create todo
2. List todos
3. Update todo status
4. Delete todo
5. Add reminder
6. List reminders
7. Delete reminder
8. Logout
> 1
Title (blank to cancel): Write blog post
Description: Write a full README
Due date (YYYY-MM-DD HH:MM, blank to skip): 2026-02-01 10:00
Todo created

> 2
[1] Write blog post (pending)
```

---

## CLI Behavior & Rules

### Authentication

- **Register**: Enter username and password. Blank username cancels.
- **Login**: Enter username and password. Blank username cancels.
- **Exit**: Quit the app.

### Todo Menu

- **Create**: Prompt for title, description, due date.

  - Due date must be in the future, UTC‑aware.

- **List**: Show todos with status.
- **Update**: Only valid statuses (`pending`, `in_progress`, `done`).
- **Delete**: Soft delete; can be undone by inspecting DB.
- **Reminders**:

  - Add reminder with valid future UTC datetime.
  - List reminders for logged‑in user’s todos.
  - Delete reminder.

You can cancel any prompt by pressing **Enter** at an input prompt.

---

## Input Handling Philosophy

To reduce errors:

- Blank input usually cancels the current operation (not the app).
- Invalid numeric input (like entering `goat` instead of `3`) is caught and re‑prompted.
- All menu handlers validate before calling business logic.
- Datetimes are always UTC‑aware to avoid mismatched comparisons.

---

## Database Design

The app uses a file‑based SQLite database (`todo.db`). Tables are created automatically at first run.

**Users**

| Field         | Type        | Notes          |
| ------------- | ----------- | -------------- |
| id            | INTEGER PK  | Auto‑generated |
| username      | TEXT UNIQUE | Required       |
| password_hash | TEXT        | Bcrypt hashed  |
| created_at    | DATETIME    | UTC timestamp  |
| updated_at    | DATETIME    | Optional       |
| deleted_at    | DATETIME    | Soft delete    |

**Todos**

| Field       | Type       | Notes                            |
| ----------- | ---------- | -------------------------------- |
| id          | INTEGER PK | Auto‑generated                   |
| user_id     | INTEGER    | Foreign key to users             |
| title       | TEXT       | Required                         |
| description | TEXT       | Optional                         |
| status      | TEXT       | `pending`, `in_progress`, `done` |
| created_at  | DATETIME   | UTC timestamp                    |
| updated_at  | DATETIME   | Optional                         |
| due_date    | DATETIME   | Optional UTC                     |
| deleted_at  | DATETIME   | Soft delete                      |

**Reminders**

| Field      | Type       | Notes                |
| ---------- | ---------- | -------------------- |
| id         | INTEGER PK | Auto‑generated       |
| todo_id    | INTEGER    | Foreign key to todos |
| remind_at  | DATETIME   | UTC timestamp        |
| created_at | DATETIME   | UTC timestamp        |
| updated_at | DATETIME   | Optional             |
| deleted_at | DATETIME   | Soft delete          |

Foreign keys are enforced via:

```sql
PRAGMA foreign_keys = ON;
```

---

## Extending the Application

You can extend this project in several directions:

- Add **categories or tags** for todos
- Create a **search/filter interface**
- Add **due‑soon notifications**
- Add a **REST API** layer using FastAPI
- Add **export/import** of todos

---

## Contributing

If you want to contribute:

1. Fork the repository
2. Create a descriptive branch
3. Submit a pull request with clear tests

---

## License

This project is released under the **MIT License**.
