from typing import Tuple, Optional, List
from datetime import datetime
from src.models import Task, TaskList


def add_task(title: str, description: Optional[str] = None, task_list: TaskList = None,
             *, due_date: Optional[datetime] = None, priority: str = "Medium", tags: Optional[List[str]] = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Add a new task to the task list.

    Args:
        title: Required task title (1-255 characters)
        description: Optional task description (0-1000 characters)
        task_list: The TaskList instance to add the task to
        due_date: Optional due date for the task (keyword-only)
        priority: Priority level ("High", "Medium", "Low", default "Medium") (keyword-only)
        tags: Optional list of tags for the task (keyword-only)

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
        - (False, "Priority must be one of: High, Medium, Low", None)
        - (False, "Task list is full (max 1000 tasks)", None)
    """
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    # Check if task list is full (max 1000 tasks per spec SC-004)
    if task_list.size >= 1000:
        return False, "Task list is full (max 1000 tasks)", None

    try:
        # Validate title
        if not title or title.strip() == "":
            return False, "Title cannot be empty", None

        if len(title) > 255:
            return False, "Title exceeds 255 character limit", None

        # Validate description if provided
        if description and len(description) > 1000:
            return False, "Description exceeds 1000 character limit", None

        # Validate priority
        if priority not in ["High", "Medium", "Low"]:
            return False, "Priority must be one of: High, Medium, Low", None

        # Create task with next available ID
        task_id = task_list.get_next_id()
        task = Task(id=task_id, title=title.strip(), description=description,
                   due_date=due_date, priority=priority, tags=tags)

        # Add task to the list
        task_list.add_task(task)

        return True, f"Task '{task.title}' added successfully", task

    except ValueError as e:
        # Handle validation errors from Task creation
        return False, str(e), None
    except Exception as e:
        return False, f"Unexpected error: {str(e)}", None


def validate_date_format(date_string: str) -> Tuple[bool, str, Optional[datetime]]:
    """
    Validate and parse date string in YYYY-MM-DD or YYYY-MM-DD HH:MM format.

    Args:
        date_string: Date string to validate and parse

    Returns:
        Tuple[bool, str, Optional[datetime]]: (success, message, parsed_datetime_or_none)
    """
    if not date_string:
        return False, "Date string cannot be empty", None

    formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M"]

    for fmt in formats:
        try:
            parsed_date = datetime.strptime(date_string.strip(), fmt)
            return True, "Date parsed successfully", parsed_date
        except ValueError:
            continue

    return False, f"Invalid date format. Expected YYYY-MM-DD or YYYY-MM-DD HH:MM, got: {date_string}", None


def validate_priority(priority: str) -> Tuple[bool, str]:
    """
    Validate priority level.

    Args:
        priority: Priority level to validate

    Returns:
        Tuple[bool, str]: (success, message)
    """
    if priority not in ["High", "Medium", "Low"]:
        return False, f"Priority must be one of: High, Medium, Low, got: {priority}"

    return True, "Priority is valid"


def get_overdue_tasks(task_list: TaskList) -> List[Task]:
    """
    Get all overdue tasks from the task list.

    Args:
        task_list: The TaskList to check for overdue tasks

    Returns:
        List[Task]: List of overdue tasks
    """
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    overdue_tasks = []
    for task in task_list.get_all_tasks():
        if task.is_overdue():
            overdue_tasks.append(task)

    return overdue_tasks


def search_tasks(keyword: str, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Search tasks by keyword in title or description.

    Args:
        keyword: Keyword to search for
        task_list: The TaskList to search in

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_matching_tasks)
    """
    if not keyword:
        return False, "Keyword cannot be empty", []

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    keyword_lower = keyword.lower()
    matching_tasks = []

    for task in task_list.get_all_tasks():
        # Check if keyword is in title or description (case-insensitive)
        if keyword_lower in task.title.lower() or (task.description and keyword_lower in task.description.lower()):
            matching_tasks.append(task)

    return True, f"Found {len(matching_tasks)} matching tasks", matching_tasks


def filter_tasks(filters: dict, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Filter tasks based on provided filter criteria.

    Args:
        filters: Dictionary containing filter criteria
                 Supported keys: status, priority, tags, date_range, overdue, due_today
        task_list: The TaskList to filter

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_filtered_tasks)
    """
    if filters is None:
        filters = {}

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    all_tasks = task_list.get_all_tasks()
    filtered_tasks = []

    for task in all_tasks:
        # Check status filter (pending/completed)
        if 'status' in filters:
            if filters['status'] == 'pending' and task.is_complete:
                continue
            if filters['status'] == 'completed' and not task.is_complete:
                continue

        # Check priority filter
        if 'priority' in filters:
            if task.priority != filters['priority']:
                continue

        # Check tags filter
        if 'tags' in filters and isinstance(filters['tags'], list):
            # Check if task has any of the specified tags (OR logic for tags)
            if not any(tag in task.tags for tag in filters['tags']):
                continue

        # Check date range filter
        if 'date_range' in filters:
            date_range = filters['date_range']
            if task.due_date:
                if 'start_date' in date_range and task.due_date < date_range['start_date']:
                    continue
                if 'end_date' in date_range and task.due_date > date_range['end_date']:
                    continue

        # Check overdue filter
        if 'overdue' in filters and filters['overdue'] and not task.is_overdue():
            continue

        # Check due today filter
        if 'due_today' in filters and filters['due_today'] and not task.is_due_today():
            continue

        filtered_tasks.append(task)

    return True, f"Found {len(filtered_tasks)} filtered tasks", filtered_tasks


def sort_tasks(tasks: List[Task], sort_by: str = "created_at", ascending: bool = True) -> Tuple[bool, str, List[Task]]:
    """
    Sort tasks by specified criteria.

    Args:
        tasks: List of tasks to sort
        sort_by: Criteria to sort by ("due_date", "priority", "created_at", "title")
        ascending: Sort order (True for ascending, False for descending)

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, sorted_list_of_tasks)
    """
    if not tasks:
        return True, "No tasks to sort", []

    # Define priority order for sorting
    priority_order = {"High": 0, "Medium": 1, "Low": 2}

    try:
        if sort_by == "due_date":
            # Sort by due date, with None values at the end
            sorted_tasks = sorted(tasks,
                                key=lambda t: (t.due_date is None, t.due_date),
                                reverse=not ascending)
        elif sort_by == "priority":
            # Sort by priority based on defined order
            sorted_tasks = sorted(tasks,
                                key=lambda t: priority_order.get(t.priority, 3),  # Default to low if invalid
                                reverse=not ascending)
        elif sort_by == "title":
            # Sort by title alphabetically
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.title.lower(),
                                reverse=not ascending)
        elif sort_by == "created_at":
            # Sort by creation date
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)
        else:
            # Default to creation date if invalid sort_by
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)

        return True, f"Tasks sorted by {sort_by}", sorted_tasks

    except Exception as e:
        return False, f"Error sorting tasks: {str(e)}", tasks


def get_all_tasks(task_list: TaskList = None) -> Tuple[bool, str, Optional[List[Task]]]:
    """
    Retrieve all tasks from the task list.

    Args:
        task_list: The TaskList instance to get tasks from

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
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    try:
        tasks = task_list.get_all_tasks()
        if len(tasks) == 0:
            return True, "Task list is empty", tasks
        else:
            return True, f"Retrieved {len(tasks)} tasks", tasks
    except Exception as e:
        return False, f"Error retrieving tasks: {str(e)}", None


def update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None, task_list: TaskList = None,
                *, due_date: Optional[datetime] = None, priority: Optional[str] = None, tags: Optional[List[str]] = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Update an existing task's title, description, due date, priority, and/or tags.
    This function maintains backward compatibility with the old signature by using keyword-only arguments for new parameters.

    Args:
        task_id: The ID of the task to update (1-based)
        title: New title (if provided)
        description: New description (if provided)
        task_list: The TaskList instance containing the task
        due_date: New due date (if provided) - NEW (keyword-only)
        priority: New priority level (if provided) - NEW (keyword-only)
        tags: New tags list (if provided) - NEW (keyword-only)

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
        - (False, "Priority must be one of: High, Medium, Low", None)
    """
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    try:
        # Attempt to update the task
        success = task_list.update_task(task_id, title, description, due_date, priority, tags)

        if not success:
            return False, f"Task with ID {task_id} not found", None

        # Get the updated task
        updated_task = task_list.get_task_by_id(task_id)
        return True, "Task updated successfully", updated_task

    except ValueError as e:
        # Handle validation errors
        return False, str(e), None
    except Exception as e:
        return False, f"Unexpected error: {str(e)}", None


def validate_date_format(date_string: str) -> Tuple[bool, str, Optional[datetime]]:
    """
    Validate and parse date string in YYYY-MM-DD or YYYY-MM-DD HH:MM format.

    Args:
        date_string: Date string to validate and parse

    Returns:
        Tuple[bool, str, Optional[datetime]]: (success, message, parsed_datetime_or_none)
    """
    if not date_string:
        return False, "Date string cannot be empty", None

    formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M"]

    for fmt in formats:
        try:
            parsed_date = datetime.strptime(date_string.strip(), fmt)
            return True, "Date parsed successfully", parsed_date
        except ValueError:
            continue

    return False, f"Invalid date format. Expected YYYY-MM-DD or YYYY-MM-DD HH:MM, got: {date_string}", None


def validate_priority(priority: str) -> Tuple[bool, str]:
    """
    Validate priority level.

    Args:
        priority: Priority level to validate

    Returns:
        Tuple[bool, str]: (success, message)
    """
    if priority not in ["High", "Medium", "Low"]:
        return False, f"Priority must be one of: High, Medium, Low, got: {priority}"

    return True, "Priority is valid"


def get_overdue_tasks(task_list: TaskList) -> List[Task]:
    """
    Get all overdue tasks from the task list.

    Args:
        task_list: The TaskList to check for overdue tasks

    Returns:
        List[Task]: List of overdue tasks
    """
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    overdue_tasks = []
    for task in task_list.get_all_tasks():
        if task.is_overdue():
            overdue_tasks.append(task)

    return overdue_tasks


def search_tasks(keyword: str, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Search tasks by keyword in title or description.

    Args:
        keyword: Keyword to search for
        task_list: The TaskList to search in

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_matching_tasks)
    """
    if not keyword:
        return False, "Keyword cannot be empty", []

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    keyword_lower = keyword.lower()
    matching_tasks = []

    for task in task_list.get_all_tasks():
        # Check if keyword is in title or description (case-insensitive)
        if keyword_lower in task.title.lower() or (task.description and keyword_lower in task.description.lower()):
            matching_tasks.append(task)

    return True, f"Found {len(matching_tasks)} matching tasks", matching_tasks


def filter_tasks(filters: dict, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Filter tasks based on provided filter criteria.

    Args:
        filters: Dictionary containing filter criteria
                 Supported keys: status, priority, tags, date_range, overdue, due_today
        task_list: The TaskList to filter

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_filtered_tasks)
    """
    if filters is None:
        filters = {}

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    all_tasks = task_list.get_all_tasks()
    filtered_tasks = []

    for task in all_tasks:
        # Check status filter (pending/completed)
        if 'status' in filters:
            if filters['status'] == 'pending' and task.is_complete:
                continue
            if filters['status'] == 'completed' and not task.is_complete:
                continue

        # Check priority filter
        if 'priority' in filters:
            if task.priority != filters['priority']:
                continue

        # Check tags filter
        if 'tags' in filters and isinstance(filters['tags'], list):
            # Check if task has any of the specified tags (OR logic for tags)
            if not any(tag in task.tags for tag in filters['tags']):
                continue

        # Check date range filter
        if 'date_range' in filters:
            date_range = filters['date_range']
            if task.due_date:
                if 'start_date' in date_range and task.due_date < date_range['start_date']:
                    continue
                if 'end_date' in date_range and task.due_date > date_range['end_date']:
                    continue

        # Check overdue filter
        if 'overdue' in filters and filters['overdue'] and not task.is_overdue():
            continue

        # Check due today filter
        if 'due_today' in filters and filters['due_today'] and not task.is_due_today():
            continue

        filtered_tasks.append(task)

    return True, f"Found {len(filtered_tasks)} filtered tasks", filtered_tasks


def sort_tasks(tasks: List[Task], sort_by: str = "created_at", ascending: bool = True) -> Tuple[bool, str, List[Task]]:
    """
    Sort tasks by specified criteria.

    Args:
        tasks: List of tasks to sort
        sort_by: Criteria to sort by ("due_date", "priority", "created_at", "title")
        ascending: Sort order (True for ascending, False for descending)

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, sorted_list_of_tasks)
    """
    if not tasks:
        return True, "No tasks to sort", []

    # Define priority order for sorting
    priority_order = {"High": 0, "Medium": 1, "Low": 2}

    try:
        if sort_by == "due_date":
            # Sort by due date, with None values at the end
            sorted_tasks = sorted(tasks,
                                key=lambda t: (t.due_date is None, t.due_date),
                                reverse=not ascending)
        elif sort_by == "priority":
            # Sort by priority based on defined order
            sorted_tasks = sorted(tasks,
                                key=lambda t: priority_order.get(t.priority, 3),  # Default to low if invalid
                                reverse=not ascending)
        elif sort_by == "title":
            # Sort by title alphabetically
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.title.lower(),
                                reverse=not ascending)
        elif sort_by == "created_at":
            # Sort by creation date
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)
        else:
            # Default to creation date if invalid sort_by
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)

        return True, f"Tasks sorted by {sort_by}", sorted_tasks

    except Exception as e:
        return False, f"Error sorting tasks: {str(e)}", tasks


def delete_task(task_id: int, task_list: TaskList = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Delete a task from the task list.

    Args:
        task_id: The ID of the task to delete (1-based)
        task_list: The TaskList instance containing the task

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
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    try:
        deleted_task = task_list.delete_task(task_id)

        if deleted_task is None:
            return False, f"Task with ID {task_id} not found", None

        return True, f"Task '{deleted_task.title}' deleted successfully", deleted_task

    except Exception as e:
        return False, f"Unexpected error: {str(e)}", None


def validate_date_format(date_string: str) -> Tuple[bool, str, Optional[datetime]]:
    """
    Validate and parse date string in YYYY-MM-DD or YYYY-MM-DD HH:MM format.

    Args:
        date_string: Date string to validate and parse

    Returns:
        Tuple[bool, str, Optional[datetime]]: (success, message, parsed_datetime_or_none)
    """
    if not date_string:
        return False, "Date string cannot be empty", None

    formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M"]

    for fmt in formats:
        try:
            parsed_date = datetime.strptime(date_string.strip(), fmt)
            return True, "Date parsed successfully", parsed_date
        except ValueError:
            continue

    return False, f"Invalid date format. Expected YYYY-MM-DD or YYYY-MM-DD HH:MM, got: {date_string}", None


def validate_priority(priority: str) -> Tuple[bool, str]:
    """
    Validate priority level.

    Args:
        priority: Priority level to validate

    Returns:
        Tuple[bool, str]: (success, message)
    """
    if priority not in ["High", "Medium", "Low"]:
        return False, f"Priority must be one of: High, Medium, Low, got: {priority}"

    return True, "Priority is valid"


def get_overdue_tasks(task_list: TaskList) -> List[Task]:
    """
    Get all overdue tasks from the task list.

    Args:
        task_list: The TaskList to check for overdue tasks

    Returns:
        List[Task]: List of overdue tasks
    """
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    overdue_tasks = []
    for task in task_list.get_all_tasks():
        if task.is_overdue():
            overdue_tasks.append(task)

    return overdue_tasks


def search_tasks(keyword: str, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Search tasks by keyword in title or description.

    Args:
        keyword: Keyword to search for
        task_list: The TaskList to search in

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_matching_tasks)
    """
    if not keyword:
        return False, "Keyword cannot be empty", []

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    keyword_lower = keyword.lower()
    matching_tasks = []

    for task in task_list.get_all_tasks():
        # Check if keyword is in title or description (case-insensitive)
        if keyword_lower in task.title.lower() or (task.description and keyword_lower in task.description.lower()):
            matching_tasks.append(task)

    return True, f"Found {len(matching_tasks)} matching tasks", matching_tasks


def filter_tasks(filters: dict, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Filter tasks based on provided filter criteria.

    Args:
        filters: Dictionary containing filter criteria
                 Supported keys: status, priority, tags, date_range, overdue, due_today
        task_list: The TaskList to filter

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_filtered_tasks)
    """
    if filters is None:
        filters = {}

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    all_tasks = task_list.get_all_tasks()
    filtered_tasks = []

    for task in all_tasks:
        # Check status filter (pending/completed)
        if 'status' in filters:
            if filters['status'] == 'pending' and task.is_complete:
                continue
            if filters['status'] == 'completed' and not task.is_complete:
                continue

        # Check priority filter
        if 'priority' in filters:
            if task.priority != filters['priority']:
                continue

        # Check tags filter
        if 'tags' in filters and isinstance(filters['tags'], list):
            # Check if task has any of the specified tags (OR logic for tags)
            if not any(tag in task.tags for tag in filters['tags']):
                continue

        # Check date range filter
        if 'date_range' in filters:
            date_range = filters['date_range']
            if task.due_date:
                if 'start_date' in date_range and task.due_date < date_range['start_date']:
                    continue
                if 'end_date' in date_range and task.due_date > date_range['end_date']:
                    continue

        # Check overdue filter
        if 'overdue' in filters and filters['overdue'] and not task.is_overdue():
            continue

        # Check due today filter
        if 'due_today' in filters and filters['due_today'] and not task.is_due_today():
            continue

        filtered_tasks.append(task)

    return True, f"Found {len(filtered_tasks)} filtered tasks", filtered_tasks


def sort_tasks(tasks: List[Task], sort_by: str = "created_at", ascending: bool = True) -> Tuple[bool, str, List[Task]]:
    """
    Sort tasks by specified criteria.

    Args:
        tasks: List of tasks to sort
        sort_by: Criteria to sort by ("due_date", "priority", "created_at", "title")
        ascending: Sort order (True for ascending, False for descending)

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, sorted_list_of_tasks)
    """
    if not tasks:
        return True, "No tasks to sort", []

    # Define priority order for sorting
    priority_order = {"High": 0, "Medium": 1, "Low": 2}

    try:
        if sort_by == "due_date":
            # Sort by due date, with None values at the end
            sorted_tasks = sorted(tasks,
                                key=lambda t: (t.due_date is None, t.due_date),
                                reverse=not ascending)
        elif sort_by == "priority":
            # Sort by priority based on defined order
            sorted_tasks = sorted(tasks,
                                key=lambda t: priority_order.get(t.priority, 3),  # Default to low if invalid
                                reverse=not ascending)
        elif sort_by == "title":
            # Sort by title alphabetically
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.title.lower(),
                                reverse=not ascending)
        elif sort_by == "created_at":
            # Sort by creation date
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)
        else:
            # Default to creation date if invalid sort_by
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)

        return True, f"Tasks sorted by {sort_by}", sorted_tasks

    except Exception as e:
        return False, f"Error sorting tasks: {str(e)}", tasks


def toggle_task_status(task_id: int, task_list: TaskList = None) -> Tuple[bool, str, Optional[Task]]:
    """
    Toggle a task's completion status (complete/incomplete).

    Args:
        task_id: The ID of the task to toggle (1-based)
        task_list: The TaskList instance containing the task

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
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    try:
        # Get the task before toggling to check its current status
        task = task_list.get_task_by_id(task_id)
        if task is None:
            return False, f"Task with ID {task_id} not found", None

        # Toggle the status
        success = task_list.toggle_status(task_id)
        if not success:
            return False, f"Task with ID {task_id} not found", None

        # Get the task after toggling to return the updated status
        updated_task = task_list.get_task_by_id(task_id)
        status_text = "complete" if updated_task.is_complete else "incomplete"
        message = f"Task marked as {status_text}"

        return True, message, updated_task

    except Exception as e:
        return False, f"Unexpected error: {str(e)}", None


def validate_date_format(date_string: str) -> Tuple[bool, str, Optional[datetime]]:
    """
    Validate and parse date string in YYYY-MM-DD or YYYY-MM-DD HH:MM format.

    Args:
        date_string: Date string to validate and parse

    Returns:
        Tuple[bool, str, Optional[datetime]]: (success, message, parsed_datetime_or_none)
    """
    if not date_string:
        return False, "Date string cannot be empty", None

    formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M"]

    for fmt in formats:
        try:
            parsed_date = datetime.strptime(date_string.strip(), fmt)
            return True, "Date parsed successfully", parsed_date
        except ValueError:
            continue

    return False, f"Invalid date format. Expected YYYY-MM-DD or YYYY-MM-DD HH:MM, got: {date_string}", None


def validate_priority(priority: str) -> Tuple[bool, str]:
    """
    Validate priority level.

    Args:
        priority: Priority level to validate

    Returns:
        Tuple[bool, str]: (success, message)
    """
    if priority not in ["High", "Medium", "Low"]:
        return False, f"Priority must be one of: High, Medium, Low, got: {priority}"

    return True, "Priority is valid"


def get_overdue_tasks(task_list: TaskList) -> List[Task]:
    """
    Get all overdue tasks from the task list.

    Args:
        task_list: The TaskList to check for overdue tasks

    Returns:
        List[Task]: List of overdue tasks
    """
    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    overdue_tasks = []
    for task in task_list.get_all_tasks():
        if task.is_overdue():
            overdue_tasks.append(task)

    return overdue_tasks


def search_tasks(keyword: str, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Search tasks by keyword in title or description.

    Args:
        keyword: Keyword to search for
        task_list: The TaskList to search in

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_matching_tasks)
    """
    if not keyword:
        return False, "Keyword cannot be empty", []

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    keyword_lower = keyword.lower()
    matching_tasks = []

    for task in task_list.get_all_tasks():
        # Check if keyword is in title or description (case-insensitive)
        if keyword_lower in task.title.lower() or (task.description and keyword_lower in task.description.lower()):
            matching_tasks.append(task)

    return True, f"Found {len(matching_tasks)} matching tasks", matching_tasks


def filter_tasks(filters: dict, task_list: TaskList) -> Tuple[bool, str, List[Task]]:
    """
    Filter tasks based on provided filter criteria.

    Args:
        filters: Dictionary containing filter criteria
                 Supported keys: status, priority, tags, date_range, overdue, due_today
        task_list: The TaskList to filter

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, list_of_filtered_tasks)
    """
    if filters is None:
        filters = {}

    if task_list is None:
        from src.models import TaskList
        task_list = TaskList()

    all_tasks = task_list.get_all_tasks()
    filtered_tasks = []

    for task in all_tasks:
        # Check status filter (pending/completed)
        if 'status' in filters:
            if filters['status'] == 'pending' and task.is_complete:
                continue
            if filters['status'] == 'completed' and not task.is_complete:
                continue

        # Check priority filter
        if 'priority' in filters:
            if task.priority != filters['priority']:
                continue

        # Check tags filter
        if 'tags' in filters and isinstance(filters['tags'], list):
            # Check if task has any of the specified tags (OR logic for tags)
            if not any(tag in task.tags for tag in filters['tags']):
                continue

        # Check date range filter
        if 'date_range' in filters:
            date_range = filters['date_range']
            if task.due_date:
                if 'start_date' in date_range and task.due_date < date_range['start_date']:
                    continue
                if 'end_date' in date_range and task.due_date > date_range['end_date']:
                    continue

        # Check overdue filter
        if 'overdue' in filters and filters['overdue'] and not task.is_overdue():
            continue

        # Check due today filter
        if 'due_today' in filters and filters['due_today'] and not task.is_due_today():
            continue

        filtered_tasks.append(task)

    return True, f"Found {len(filtered_tasks)} filtered tasks", filtered_tasks


def sort_tasks(tasks: List[Task], sort_by: str = "created_at", ascending: bool = True) -> Tuple[bool, str, List[Task]]:
    """
    Sort tasks by specified criteria.

    Args:
        tasks: List of tasks to sort
        sort_by: Criteria to sort by ("due_date", "priority", "created_at", "title")
        ascending: Sort order (True for ascending, False for descending)

    Returns:
        Tuple[bool, str, List[Task]]: (success, message, sorted_list_of_tasks)
    """
    if not tasks:
        return True, "No tasks to sort", []

    # Define priority order for sorting
    priority_order = {"High": 0, "Medium": 1, "Low": 2}

    try:
        if sort_by == "due_date":
            # Sort by due date, with None values at the end
            sorted_tasks = sorted(tasks,
                                key=lambda t: (t.due_date is None, t.due_date),
                                reverse=not ascending)
        elif sort_by == "priority":
            # Sort by priority based on defined order
            sorted_tasks = sorted(tasks,
                                key=lambda t: priority_order.get(t.priority, 3),  # Default to low if invalid
                                reverse=not ascending)
        elif sort_by == "title":
            # Sort by title alphabetically
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.title.lower(),
                                reverse=not ascending)
        elif sort_by == "created_at":
            # Sort by creation date
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)
        else:
            # Default to creation date if invalid sort_by
            sorted_tasks = sorted(tasks,
                                key=lambda t: t.created_at,
                                reverse=not ascending)

        return True, f"Tasks sorted by {sort_by}", sorted_tasks

    except Exception as e:
        return False, f"Error sorting tasks: {str(e)}", tasks