# Service Contracts: Phase I Todo Console App

## TaskService Interface

### Function Signatures

```python
from typing import Tuple, Optional, List
from datetime import datetime
from src.models import Task

def add_task(title: str, description: Optional[str] = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Add a new task to the task list.

    Args:
        title: Required task title (1-255 characters)
        description: Optional task description (0-1000 characters)

    Returns:
        Tuple[bool, str, Optional[Task]]: (success, message, task_object_or_none)
        - success: True if task was added, False otherwise
        - message: Human-readable result message
        - task_object_or_none: The created Task object if successful, None otherwise

    Success cases:
        - (True, "Task 'Buy groceries' added successfully", Task object)

    Error cases:
        - (False, "Title cannot be empty", None)
        - (False, "Title exceeds 255 character limit", None)
        - (False, "Description exceeds 1000 character limit", None)
        - (False, "Task list is full (max 1000 tasks)", None)
    """

def get_all_tasks() -> Tuple[bool, str, Optional[List[Task]]]:
    """
    Retrieve all tasks from the task list.

    Returns:
        Tuple[bool, str, Optional[List[Task]]]: (success, message, tasks_list_or_none)
        - success: True if retrieval was successful, False otherwise
        - message: Human-readable result message
        - tasks_list_or_none: List of Task objects if successful, None otherwise

    Success cases:
        - (True, "Retrieved 3 tasks", [Task1, Task2, Task3])
        - (True, "Task list is empty", [])

    Error cases:
        - (False, "Error retrieving tasks", None)
    """

def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Update an existing task's title and/or description.

    Args:
        task_id: The ID of the task to update (1-based)
        title: New title (if provided)
        description: New description (if provided)

    Returns:
        Tuple[bool, str, Optional[Task]]: (success, message, updated_task_or_none)
        - success: True if update was successful, False otherwise
        - message: Human-readable result message
        - updated_task_or_none: Updated Task object if successful, None otherwise

    Success cases:
        - (True, "Task updated successfully", Updated Task object)

    Error cases:
        - (False, "Task with ID 1 not found", None)
        - (False, "Title cannot be empty", None)
        - (False, "Title exceeds 255 character limit", None)
        - (False, "Description exceeds 1000 character limit", None)
    """

def delete_task(task_id: int) -> Tuple[bool, str, Optional[Task]]:
    """
    Delete a task from the task list.

    Args:
        task_id: The ID of the task to delete (1-based)

    Returns:
        Tuple[bool, str, Optional[Task]]: (success, message, deleted_task_or_none)
        - success: True if deletion was successful, False otherwise
        - message: Human-readable result message
        - deleted_task_or_none: The deleted Task object if successful, None otherwise

    Success cases:
        - (True, "Task 'Buy groceries' deleted successfully", Deleted Task object)

    Error cases:
        - (False, "Task with ID 1 not found", None)
    """

def toggle_task_status(task_id: int) -> Tuple[bool, str, Optional[Task]]:
    """
    Toggle a task's completion status (complete/incomplete).

    Args:
        task_id: The ID of the task to toggle (1-based)

    Returns:
        Tuple[bool, str, Optional[Task]]: (success, message, updated_task_or_none)
        - success: True if toggle was successful, False otherwise
        - message: Human-readable result message
        - updated_task_or_none: Updated Task object if successful, None otherwise

    Success cases:
        - (True, "Task marked as complete", Updated Task object)
        - (True, "Task marked as incomplete", Updated Task object)

    Error cases:
        - (False, "Task with ID 1 not found", None)
    """
```

### Error Handling Strategy

All service functions follow the same error handling pattern:
1. **Validation errors**: Input validation failures return (False, error_message, None)
2. **Business logic errors**: Domain-specific failures return (False, error_message, None)
3. **Success cases**: Valid operations return (True, success_message, result_object)

### Data Consistency Rules

1. **ID mapping**: Internal 0-based indexing with 1-based user interface
2. **Validation**: All inputs are validated before processing
3. **Immutability**: Task objects are updated in-place, not replaced
4. **Atomic operations**: Each service function performs a single atomic operation

### Performance Considerations

- All operations should complete in <1 second (per spec SC-008)
- Maximum 1000 tasks supported (per spec SC-004)
- Efficient lookup using ID-based indexing