from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List


@dataclass
class Task:
    """Represents a single todo item with ID, title, description, status, and creation timestamp"""
    id: int
    title: str
    description: Optional[str] = None
    is_complete: bool = False
    created_at: datetime = None
    due_date: Optional[datetime] = None
    priority: str = "Medium"
    tags: List[str] = None

    def __post_init__(self):
        """Validate task fields after initialization"""
        # Validate title
        if not self.title or self.title.strip() == "":
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(self.title) > 255:
            raise ValueError("Title exceeds 255 character limit")

        # Validate description if provided
        if self.description and len(self.description) > 1000:
            raise ValueError("Description exceeds 1000 character limit")

        # Set created_at if not provided
        if self.created_at is None:
            self.created_at = datetime.now()

        # Set tags to empty list if not provided
        if self.tags is None:
            self.tags = []

        # Validate priority if provided
        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError("Priority must be one of: High, Medium, Low")

    def is_overdue(self) -> bool:
        """Check if the task is overdue (due date is in the past and not completed)"""
        if self.due_date is None or self.is_complete:
            return False
        return self.due_date < datetime.now()

    def is_due_today(self) -> bool:
        """Check if the task is due today"""
        if self.due_date is None:
            return False
        today = datetime.now().date()
        return self.due_date.date() == today


# Priority level constants
PRIORITY_LEVELS = ["High", "Medium", "Low"]

class TaskList:
    """Collection of Task entities with operations for adding, viewing, updating, deleting, and marking complete/incomplete"""

    def __init__(self):
        self.tasks: List[Task] = []
        self._next_id: int = 1

    @property
    def size(self) -> int:
        """Return the number of tasks in the list"""
        return len(self.tasks)

    def get_next_id(self) -> int:
        """Returns the next available ID and increments the counter"""
        next_id = self._next_id
        self._next_id += 1
        return next_id

    def add_task(self, task: Task) -> bool:
        """Add a task to the list"""
        self.tasks.append(task)
        return True

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID (1-based user ID)"""
        # Convert 1-based user ID to 0-based internal index
        if task_id < 1 or task_id > len(self.tasks):
            return None
        return self.tasks[task_id - 1]

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks in the list"""
        return self.tasks[:]

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                   due_date: Optional[datetime] = None, priority: Optional[str] = None, tags: Optional[List[str]] = None) -> bool:
        """Update a task's title, description, due date, priority, and/or tags"""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        if title is not None:
            # Validate title if provided
            if not title or title.strip() == "":
                raise ValueError("Title cannot be empty or contain only whitespace")

            if len(title) > 255:
                raise ValueError("Title exceeds 255 character limit")

            task.title = title

        if description is not None:
            # Validate description if provided
            if len(description) > 1000:
                raise ValueError("Description exceeds 1000 character limit")

            task.description = description

        if due_date is not None:
            # Set due date if provided
            task.due_date = due_date

        if priority is not None:
            # Validate priority if provided
            if priority not in ["High", "Medium", "Low"]:
                raise ValueError("Priority must be one of: High, Medium, Low")
            task.priority = priority

        if tags is not None:
            # Set tags if provided
            task.tags = tags if tags is not None else []

        return True

    def delete_task(self, task_id: int) -> Optional[Task]:
        """Delete a task by its ID and return the deleted task"""
        if task_id < 1 or task_id > len(self.tasks):
            return None

        # Convert 1-based user ID to 0-based internal index
        task_index = task_id - 1
        deleted_task = self.tasks.pop(task_index)

        # Update IDs for remaining tasks after the deleted one
        for i in range(task_index, len(self.tasks)):
            self.tasks[i].id = i + 1

        # Adjust _next_id if needed
        if self._next_id > 1:
            self._next_id = len(self.tasks) + 1

        return deleted_task

    def toggle_status(self, task_id: int) -> bool:
        """Toggle a task's completion status"""
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.is_complete = not task.is_complete
        return True