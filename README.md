# Command Line Task Manager

A Python-based **command-line task manager** that allows you to add, view, update, complete, list, and delete tasks using structured commands.  
Tasks are stored persistently in a JSON file.

---

## Features

- Add new tasks with priority and optional due date  
- List pending tasks  
- List completed tasks  
- View a task by ID  
- Mark tasks as completed  
- Update task priority or due date  
- Delete tasks with confirmation  
- Persistent storage using `store.json`  
- Command-based argument parsing using `argparse` subparsers  

---

## Requirements

- Python 3.9+
- No external libraries required

---

## Installation

Clone the repository or copy the script into a directory.

No virtual environment is required.

---

## Storage

- Tasks are stored in a file named `store.json`
- The file is auto-created if it does not exist
- Each task is stored as a JSON object

Example task structure:

```json
{
    "ID": 1001,
    "title": "Finish assignment",
    "priority": 1,
    "due_date": "2025-01-10",
    "is_completed": false
}
```

---

## Usage

Run the script using:

```bash
python task_manager.py <command> [options]
```

---

## Commands

### Add a Task

```bash
python task_manager.py add "Task title" --priority 1 --due_date 2025-01-10
```

Arguments:
- `title` (required)
- `--priority`, `-p` (optional, choices: 1, 2, 3; default = 3)
- `--due_date`, `-d` (optional, format: YYYY-MM-DD)

---

### List Pending Tasks

```bash
python task_manager.py list
```

Displays all pending tasks.

---

### List Completed Tasks

```bash
python task_manager.py list completed
```

Displays all completed tasks.

---

### View a Task

```bash
python task_manager.py view <task_id>
```

Displays details of a task with the given ID.

---

### Mark Task as Completed

```bash
python task_manager.py done <task_id>
```

Marks the task as completed if it is not already completed.

---

### Update a Task

```bash
python task_manager.py update <task_id> --priority 2 --due_date 2025-02-01
```

You may update:
- priority
- due date

Rules:
- At least one option must be provided
- Task title cannot be changed

---

### Delete a Task

```bash
python task_manager.py delete <task_id>
```

You will be prompted for confirmation before deletion.

---

## ID Behavior (Important)

- Task IDs start from **1001**
- IDs are **reassigned sequentially** after deletion
- IDs are not permanent identifiers
- Always use `list` before acting on tasks

---

## Error Handling

- Empty task titles are rejected
- Invalid task IDs are handled gracefully
- Duplicate task titles are prevented
- File existence and empty-file cases are handled safely

---

## Example Workflow

```bash
python task_manager.py add "Learn argparse"
python task_manager.py list
python task_manager.py done 1001
python task_manager.py list completed
python task_manager.py update 1001 --priority 1
python task_manager.py delete 1001
```

---

## Notes

- This project focuses on **CLI design, argument parsing, and file-based persistence**
- Designed as a Python skill-refresh and learning project
- Not intended for concurrent or multi-user usage

---

## Future Improvements (Optional)

- Refactor to OOP (`Task`, `TaskStore`)
- Replace JSON storage with SQLite
- Add unit tests
- Add colored output
- Stable UUID-based task IDs

---

## Author

Built as a Python learning project.
