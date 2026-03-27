import json
import csv
import os
from .models import Task

class Storage:
    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def load_tasks(self):
        """Loads tasks from a JSON file. Returns a list of Task objects."""
        if not os.path.exists(self.filename):
            return []
        
        with open(self.filename, 'r') as f:
            try:
                data = json.load(f)
                # List comprehension to map dictionaries back to Task objects
                return [Task.from_dict(t) for t in data]
            except json.JSONDecodeError:
                return []

    def save_tasks(self, tasks):
        """Saves a list of Task objects to a JSON file."""
        with open(self.filename, 'w') as f:
            json.dump([task.to_dict() for task in tasks], f, indent=4)

    def export_csv(self, tasks, csv_filename="tasks.csv"):
        """Exports a list of Task objects to a CSV file."""
        if not tasks:
            return
        
        # Get the headers from the first task's dictionary keys
        keys = tasks[0].to_dict().keys()
        
        with open(csv_filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            for task in tasks:
                writer.writerow(task.to_dict())
