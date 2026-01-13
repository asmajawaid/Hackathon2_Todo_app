"""Task service for the Todo Console Application with scheduling extensions."""

from typing import Tuple, Optional, List, Dict, Any
from datetime import datetime
from src.models import Task, TaskList, ReminderSettings
from src.lib.datetime_utils import calculate_next_occurrence, check_end_condition


class TaskService:
    """Service class to handle task operations with scheduling extensions."""

    def __init__(self, task_list: TaskList = None):
        """Initialize the TaskService with a TaskList."""
        self.task_list = task_list if task_list is not None else TaskList()

    def add_task(
        self,
        title: str,
        description: Optional[str] = None,
        *,
        due_date: Optional[datetime] = None,
        priority: str = "Medium",
        tags: Optional[List[str]] = None,
        is_recurring: bool = False,
        recurrence_pattern: Optional[Dict] = None,
        reminder_settings: Optional[Dict] = None
    ) -> Tuple[bool, str, Optional[Task]]:
        """
        Add a new task to the task list with scheduling extensions.

        Args:
            title: Required task title (1-255 characters)
            description: Optional task description (0-1000 characters)
            due_date: Optional due date for the task (keyword-only)
            priority: Priority level ("High", "Medium", "Low", default "Medium") (keyword-only)
            tags: Optional list of tags for the task (keyword-only)
            is_recurring: Whether the task is recurring (keyword-only)
            recurrence_pattern: Pattern for recurring tasks (keyword-only)
            reminder_settings: Reminder configuration for the task (keyword-only)

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, task_object_or_none)
        """
        # Check if task list is full (max 1000 tasks per spec SC-004)
        if self.task_list.size >= 1000:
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
            task_id = self.task_list.get_next_id()
            # Handle reminder settings
            if reminder_settings is not None:
                # Create a ReminderSettings object from the dict
                if isinstance(reminder_settings, dict):
                    reminder_times = reminder_settings.get('reminder_times', [])
                    triggered = reminder_settings.get('triggered', False)
                    final_reminder_settings = ReminderSettings(reminder_times=reminder_times, triggered=triggered)
                else:
                    # If it's already a ReminderSettings object
                    final_reminder_settings = reminder_settings
            else:
                final_reminder_settings = ReminderSettings(reminder_times=[])

            task = Task(
                id=task_id,
                title=title.strip(),
                description=description,
                due_date=due_date,
                priority=priority,
                tags=tags if tags is not None else [],
                is_recurring=is_recurring,
                recurrence_pattern=recurrence_pattern if recurrence_pattern is not None else {},
                reminder_settings=final_reminder_settings
            )

            # Add task to the list
            self.task_list.add_task(task)

            return True, f"Task '{task.title}' added successfully", task

        except ValueError as e:
            # Handle validation errors from Task creation
            return False, str(e), None
        except Exception as e:
            return False, f"Unexpected error: {str(e)}", None

    def create_recurring_task(
        self,
        title: str,
        description: Optional[str] = None,
        *,
        due_date: Optional[datetime] = None,
        priority: str = "Medium",
        tags: Optional[List[str]] = None,
        recurrence_type: str,
        interval: int,
        end_condition: Optional[Dict] = None
    ) -> Tuple[bool, str, Optional[Task]]:
        """
        Create a recurring task with specified recurrence pattern.

        Args:
            title: Required task title
            description: Optional task description
            due_date: Optional due date for the task
            priority: Priority level
            tags: Optional list of tags
            recurrence_type: Type of recurrence ('daily', 'weekly', 'monthly')
            interval: Interval for recurrence (every N days/weeks/months)
            end_condition: Optional end condition (type and value)

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, task_object_or_none)
        """
        # Validate recurrence parameters
        if recurrence_type.lower() not in ['daily', 'weekly', 'monthly']:
            return False, f"Invalid recurrence type: {recurrence_type}. Must be 'daily', 'weekly', or 'monthly'", None

        if not isinstance(interval, int) or interval <= 0:
            return False, f"Interval must be a positive integer, got: {interval}", None

        # Prepare recurrence pattern
        recurrence_pattern = {
            'type': recurrence_type,
            'interval': interval,
            'end_condition': end_condition if end_condition is not None else {},
            'next_occurrence': due_date  # Will be calculated based on recurrence pattern
        }

        # Create the recurring task
        return self.add_task(
            title=title,
            description=description,
            due_date=due_date,
            priority=priority,
            tags=tags,
            is_recurring=True,
            recurrence_pattern=recurrence_pattern
        )

    def complete_task(self, task_id: int) -> Tuple[bool, str, Optional[Task]]:
        """
        Complete a task. If the task is recurring, create a new instance based on the recurrence pattern.

        Args:
            task_id: The ID of the task to complete

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, updated_task_or_none)
        """
        task = self.task_list.get_task_by_id(task_id)
        if not task:
            return False, f"Task with ID {task_id} not found", None

        # Mark the current task as complete
        task.is_complete = True
        message = f"Task '{task.title}' marked as complete"

        # Check if this is a recurring task and needs to create a new instance
        if task.is_recurring and task.recurrence_pattern:
            # Check if end condition is met
            occurrence_count = task.recurrence_pattern.get('occurrence_count', 1)
            if not check_end_condition(task.recurrence_pattern, occurrence_count, datetime.now()):
                # Calculate the next occurrence
                current_due_date = task.due_date or datetime.now()
                next_due_date = calculate_next_occurrence(
                    current_due_date,
                    task.recurrence_pattern['type'],
                    task.recurrence_pattern['interval']
                )

                # Create a new task with the same properties but updated due date
                new_task_id = self.task_list.get_next_id()

                # Create a new ReminderSettings with reset triggered status
                new_reminder_settings = ReminderSettings(
                    reminder_times=task.reminder_settings.reminder_times,
                    triggered=False  # Reset triggered status for new instance
                )

                new_task = Task(
                    id=new_task_id,
                    title=task.title,
                    description=task.description,
                    due_date=next_due_date,
                    priority=task.priority,
                    tags=task.tags,
                    is_recurring=task.is_recurring,
                    recurrence_pattern=task.recurrence_pattern,
                    reminder_settings=new_reminder_settings
                )

                # Update occurrence count in the recurrence pattern
                new_task.recurrence_pattern['occurrence_count'] = occurrence_count + 1

                # Add the new recurring task to the list
                self.task_list.add_task(new_task)
                message += f" and new recurring instance created with ID {new_task_id}"

        return True, message, task

    def update_recurring_task(
        self,
        task_id: int,
        *,
        recurrence_type: Optional[str] = None,
        interval: Optional[int] = None,
        end_condition: Optional[Dict] = None
    ) -> Tuple[bool, str, Optional[Task]]:
        """
        Update recurring task properties for an existing recurring task.

        Args:
            task_id: The ID of the task to update (1-based)
            recurrence_type: New recurrence type (if provided) - NEW (keyword-only)
            interval: New recurrence interval (if provided) - NEW (keyword-only)
            end_condition: New end condition (if provided) - NEW (keyword-only)

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, updated_task_or_none)
        """
        try:
            # Get the existing task
            existing_task = self.task_list.get_task_by_id(task_id)
            if not existing_task:
                return False, f"Task with ID {task_id} not found", None

            # Verify that this is a recurring task
            if not existing_task.is_recurring:
                return False, f"Task with ID {task_id} is not a recurring task", None

            # Update recurrence pattern if provided
            if existing_task.recurrence_pattern is None:
                existing_task.recurrence_pattern = {}

            if recurrence_type is not None:
                if recurrence_type.lower() not in ['daily', 'weekly', 'monthly']:
                    return False, f"Invalid recurrence type: {recurrence_type}. Must be 'daily', 'weekly', or 'monthly'", None
                existing_task.recurrence_pattern['type'] = recurrence_type

            if interval is not None:
                if not isinstance(interval, int) or interval <= 0:
                    return False, f"Interval must be a positive integer, got: {interval}", None
                existing_task.recurrence_pattern['interval'] = interval

            if end_condition is not None:
                existing_task.recurrence_pattern['end_condition'] = end_condition

            return True, "Recurring task updated successfully", existing_task

        except ValueError as e:
            # Handle validation errors
            return False, str(e), None
        except Exception as e:
            return False, f"Unexpected error: {str(e)}", None

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        *,
        due_date: Optional[datetime] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
        is_recurring: Optional[bool] = None,
        recurrence_pattern: Optional[Dict] = None,
        reminder_settings: Optional[Dict] = None
    ) -> Tuple[bool, str, Optional[Task]]:
        """
        Update an existing task's properties including scheduling properties.

        Args:
            task_id: The ID of the task to update (1-based)
            title: New title (if provided)
            description: New description (if provided)
            due_date: New due date (if provided) - NEW (keyword-only)
            priority: New priority level (if provided) - NEW (keyword-only)
            tags: New tags list (if provided) - NEW (keyword-only)
            is_recurring: New recurring status (if provided) - NEW (keyword-only)
            recurrence_pattern: New recurrence pattern (if provided) - NEW (keyword-only)
            reminder_settings: New reminder settings (if provided) - NEW (keyword-only)

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, updated_task_or_none)
        """
        try:
            # Get the existing task
            existing_task = self.task_list.get_task_by_id(task_id)
            if not existing_task:
                return False, f"Task with ID {task_id} not found", None

            # Update fields if provided
            if title is not None:
                # Validate title if provided
                if not title or title.strip() == "":
                    return False, "Title cannot be empty", None

                if len(title) > 255:
                    return False, "Title exceeds 255 character limit", None

                existing_task.title = title

            if description is not None:
                # Validate description if provided
                if len(description) > 1000:
                    return False, "Description exceeds 1000 character limit", None

                existing_task.description = description

            if due_date is not None:
                # Set due date if provided
                existing_task.due_date = due_date

            if priority is not None:
                # Validate priority if provided
                if priority not in ["High", "Medium", "Low"]:
                    return False, "Priority must be one of: High, Medium, Low", None
                existing_task.priority = priority

            if tags is not None:
                # Set tags if provided
                existing_task.tags = tags if tags is not None else []

            if is_recurring is not None:
                existing_task.is_recurring = is_recurring

            if recurrence_pattern is not None:
                existing_task.recurrence_pattern = recurrence_pattern

            if reminder_settings is not None:
                # Create a ReminderSettings object from the dict
                if isinstance(reminder_settings, dict):
                    reminder_times = reminder_settings.get('reminder_times', [])
                    triggered = reminder_settings.get('triggered', False)
                    existing_task.reminder_settings = ReminderSettings(reminder_times=reminder_times, triggered=triggered)
                else:
                    # If it's already a ReminderSettings object
                    existing_task.reminder_settings = reminder_settings

            return True, "Task updated successfully", existing_task

        except ValueError as e:
            # Handle validation errors
            return False, str(e), None
        except Exception as e:
            return False, f"Unexpected error: {str(e)}", None

    def delete_task(self, task_id: int) -> Tuple[bool, str, Optional[Task]]:
        """
        Delete a task from the task list.

        Args:
            task_id: The ID of the task to delete (1-based)

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, deleted_task_or_none)
        """
        try:
            deleted_task = self.task_list.delete_task(task_id)

            if deleted_task is None:
                return False, f"Task with ID {task_id} not found", None

            return True, f"Task '{deleted_task.title}' deleted successfully", deleted_task

        except Exception as e:
            return False, f"Unexpected error: {str(e)}", None

    def get_task_by_id(self, task_id: int) -> Tuple[bool, str, Optional[Task]]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve (1-based)

        Returns:
            Tuple[bool, str, Optional[Task]]: (success, message, task_object_or_none)
        """
        try:
            task = self.task_list.get_task_by_id(task_id)
            if task is None:
                return False, f"Task with ID {task_id} not found", None

            return True, f"Task retrieved successfully", task

        except Exception as e:
            return False, f"Unexpected error: {str(e)}", None

    def get_all_tasks(self) -> Tuple[bool, str, List[Task]]:
        """
        Get all tasks from the task list.

        Returns:
            Tuple[bool, str, List[Task]]: (success, message, list_of_tasks)
        """
        try:
            tasks = self.task_list.get_all_tasks()
            if len(tasks) == 0:
                return True, "Task list is empty", tasks
            else:
                return True, f"Retrieved {len(tasks)} tasks", tasks
        except Exception as e:
            return False, f"Error retrieving tasks: {str(e)}", []

    def filter_tasks_by_scheduling(self, filters: Dict[str, Any]) -> Tuple[bool, str, List[Task]]:
        """
        Filter tasks based on scheduling properties.

        Args:
            filters: Dictionary containing scheduling filter criteria
                     Supported keys: is_recurring, recurrence_type, has_reminders, reminder_time

        Returns:
            Tuple[bool, str, List[Task]]: (success, message, list_of_filtered_tasks)
        """
        try:
            all_tasks = self.task_list.get_all_tasks()
            filtered_tasks = []

            for task in all_tasks:
                include_task = True

                # Check recurring filter
                if 'is_recurring' in filters:
                    if filters['is_recurring'] != task.is_recurring:
                        include_task = False

                # Check recurrence type filter
                if 'recurrence_type' in filters and include_task:
                    if task.is_recurring and task.recurrence_pattern:
                        if task.recurrence_pattern.get('type') != filters['recurrence_type']:
                            include_task = False
                    else:
                        # Task is not recurring but filter is looking for recurring tasks
                        if filters['recurrence_type'] is not None:
                            include_task = False

                # Check has reminders filter
                if 'has_reminders' in filters and include_task:
                    has_reminders = bool(task.reminder_settings and task.reminder_settings.reminder_times)
                    if filters['has_reminders'] != has_reminders:
                        include_task = False

                # Check reminder time filter
                if 'reminder_time' in filters and include_task:
                    reminder_times = task.reminder_settings.reminder_times if task.reminder_settings else []
                    if filters['reminder_time'] not in reminder_times:
                        include_task = False

                if include_task:
                    filtered_tasks.append(task)

            return True, f"Found {len(filtered_tasks)} filtered tasks", filtered_tasks

        except Exception as e:
            return False, f"Error filtering tasks: {str(e)}", []