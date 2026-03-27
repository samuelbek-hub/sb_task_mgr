import argparse
import sys
import os
from task_manager.core import TaskManager

def main():
    parser = argparse.ArgumentParser(description="Command-Line Task Manager")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # 'add' command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")
    add_parser.add_argument("-d", "--desc", default="", help="Description of the task")
    add_parser.add_argument("-p", "--priority", choices=["Low", "Normal", "High"], default="Normal", help="Task priority")
    add_parser.add_argument("--deadline", help="Deadline (e.g., YYYY-MM-DD)")

    # 'list' command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.add_argument("--pending", action="store_true", help="Show only pending tasks")

    # 'complete' command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as completed")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # 'export' command
    export_parser = subparsers.add_parser("export", help="Export tasks to CSV")
    export_parser.add_argument("-f", "--file", default="tasks.csv", help="CSV filename")

    # Check if arguments were provided
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()
    manager = TaskManager()

    if args.command == "add":
        task = manager.add_task(args.title, args.desc, args.priority, args.deadline)
        print(f"Task '{task.title}' added successfully with ID {task.id}.")
    
    elif args.command == "list":
        tasks = manager.list_tasks(include_completed=not args.pending)
        if not tasks:
            print("No tasks found.")
            return
            
        print(f"{'ID':<5} | {'Title':<20} | {'Priority':<8} | {'Deadline':<10} | {'Status'}")
        print("-" * 65)
        for t in tasks:
            status = "Done" if t.completed else "Pending"
            deadline = t.deadline if t.deadline else "None"
            print(f"{t.id:<5} | {t.title:<20} | {t.priority:<8} | {deadline:<10} | {status}")
            
    elif args.command == "complete":
        task = manager.complete_task(args.id)
        if task:
            print(f"Task {task.id} marked as completed.")
        else:
            print(f"Task {args.id} not found.")
            
    elif args.command == "export":
        manager.export_to_csv(args.file)
        print(f"Tasks successfully exported to {os.path.abspath(args.file)}")

if __name__ == "__main__":
    main()
