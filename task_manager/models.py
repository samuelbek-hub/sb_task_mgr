class Task:
    def __init__(self, task_id, title, description="", priority="Normal", deadline=None, completed=False):
        self.id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.deadline = deadline
        self.completed = completed

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "deadline": self.deadline,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        # We handle data loaded from dict and map it appropriately
        return cls(
            task_id=data.get("id"),
            title=data.get("title"),
            description=data.get("description", ""),
            priority=data.get("priority", "Normal"),
            deadline=data.get("deadline"),
            completed=data.get("completed", False)
        )
