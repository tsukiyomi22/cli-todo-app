**Terminal Todo App**
======================

A simple, command-line based Todo application with persistent storage.

### Features

* Create, read, update, and delete todo items
* Persistent storage using a SQLite database
* Supports multiple lists (e.g., work, personal)
* Supports tagging and filtering of todos

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

1. Add new todo item:
   ```bash
todo add <task> --list=<list_name>
```
   Example: `todo add Buy milk --list=work`

2. View all todo items:
   ```
todo list --all
```

3. Delete todo item:
   ```
todo delete <task_id>
```
   Example: `todo delete 1` (replace with actual task ID)

### Usage

For more information on available commands and options, run:
```bash
todo --help
```
Visit [GitHub repository](https://github.com/your-username/terminal-todo-app) for source code and documentation.