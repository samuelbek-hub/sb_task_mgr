<<<<<<< HEAD
# Command-Line Task Manager

A simple, Pythonic Command-Line Task Manager using modular design and built-in standard libraries.

## Features
- Modular code architecture (Separation of concerns).
- Uses standard library `argparse`, `json`, `csv`, `os`, and `sys`.
- Priority and deadline support for tasks.
- Export all tasks to CSV directly from the command line.
- Persistent task storage using JSON format.

## Setup
No external dependencies required! Just basic Python.

1. Navigate to your project directory.
2. Run `main.py` globally or via python.

```bash
python main.py
```

## Usage commands

### Add a task
```bash
python main.py add "Buy Groceries" --desc "Milk, bread, and eggs" -p High --deadline 2026-03-30
```

### List tasks
```bash
python main.py list
python main.py list --pending
```

### Complete a task
```bash
python main.py complete <Task ID>
```

### Export to CSV
```bash
python main.py export
python main.py export -f custom_file_name.csv
```
=======
# sb_task_mgr
>>>>>>> d82a6706a9d865eb333f9498e9e2cb4ab0b8ccba
