from .models import Task
from .storage import Storage

class TaskManager:
    def __init__(self, storage=None):
        self.storage = storage or Storage()
        self.tasks = self.storage.load_tasks()

    def _get_next_id(self):
        """Determines the next available unique ID for a new task."""
        if not self.tasks:
            return 1
        return max(task.id for task in self.tasks) + 1

    def add_task(self, title, description="", priority="Normal", deadline=None):
        new_task = Task(self._get_next_id(), title, description, priority, deadline)
        self.tasks.append(new_task)
        self.storage.save_tasks(self.tasks)
        return new_task

    def complete_task(self, task_id):
        # Filtering using a generator expression to find the matching task
        task = next((t for t in self.tasks if t.id == task_id), None)
        if task:
            task.completed = True
            self.storage.save_tasks(self.tasks)
            return task
        return None

    def list_tasks(self, include_completed=True):
        if include_completed:
            return self.tasks
            
        # Returning pending tasks using list comprehension
        return [task for task in self.tasks if not task.completed]
        
    def export_to_csv(self, filename="tasks.csv"):
        self.storage.export_csv(self.tasks, filename)
