"""CLI menu for the Todo Console Application with scheduling extensions."""

from typing import Tuple, Optional, List
from datetime import datetime
from src.models import Task, TaskList, ReminderSettings
from src.services.task_service import TaskService
from src.services.reminder_service import ReminderService
from src.lib.datetime_utils import validate_date_format


def display_menu():
    """Display the main menu options with scheduling extensions."""
    print("\nTODO CONSOLE APP WITH SCHEDULING")
    print("================================")
    print("1. Add Task")
    print("2. Add Recurring Task")
    print("3. View All Tasks")
    print("4. Search Tasks")
    print("5. Filter Tasks")
    print("6. Sort Tasks")
    print("7. Update Task")
    print("8. Update Recurring Task")
    print("9. Delete Task")
    print("10. Mark Task Complete/Incomplete")
    print("11. Set Task Reminders")
    print("12. View Due Reminders")
    print("13. Exit")
    print()


def get_task_input() -> Tuple[str, Optional[str], Optional[datetime], str, List[str]]:
    """Get basic task input from user."""
    title = input("Enter task title: ").strip()
    description_input = input("Enter task description (optional, press Enter to skip): ").strip()
    description = description_input if description_input else None

    # Get due date
    due_date_input = input("Enter due date (optional, format: YYYY-MM-DD or YYYY-MM-DD HH:MM, press Enter to skip): ").strip()
    due_date = None
    if due_date_input:
        success, message, parsed_date = validate_date_format(due_date_input)
        if success:
            due_date = parsed_date
        else:
            print(f"Invalid date format: {message}. Due date will be skipped.")

    # Get priority
    priority_input = input("Enter priority (High/Medium/Low, default: Medium): ").strip().title()
    if not priority_input or priority_input not in ["High", "Medium", "Low"]:
        if priority_input:
            print(f"Invalid priority: {priority_input}. Using 'Medium' as default.")
        priority_input = "Medium"

    # Get tags
    tags_input = input("Enter tags (comma-separated, optional, press Enter to skip): ").strip()
    tags = []
    if tags_input:
        # Split tags by comma and clean them up
        tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]

    return title, description, due_date, priority_input, tags


def get_recurring_task_input() -> Tuple[str, Optional[str], Optional[datetime], str, List[str], str, int, dict]:
    """Get recurring task input from user."""
    # Get basic task information
    title, description, due_date, priority, tags = get_task_input()

    # Get recurrence information
    print("\nRecurrence Options:")
    print("1. Daily")
    print("2. Weekly")
    print("3. Monthly")

    recurrence_choice = input("Select recurrence type (1-3): ").strip()
    recurrence_map = {'1': 'daily', '2': 'weekly', '3': 'monthly'}
    recurrence_type = recurrence_map.get(recurrence_choice, 'daily')

    interval_input = input("Enter recurrence interval (e.g., every N days/weeks/months, default: 1): ").strip()
    try:
        interval = int(interval_input) if interval_input else 1
    except ValueError:
        print("Invalid interval. Using 1 as default.")
        interval = 1

    # Get end condition
    print("\nEnd Condition Options:")
    print("1. No end date (indefinite)")
    print("2. Specific date")
    print("3. Number of occurrences")

    end_choice = input("Select end condition (1-3, default: 1): ").strip()
    end_condition = {}

    if end_choice == '2':
        end_date_input = input("Enter end date (format: YYYY-MM-DD): ").strip()
        if end_date_input:
            success, message, parsed_date = validate_date_format(end_date_input)
            if success:
                end_condition = {
                    'type': 'Date',
                    'value': parsed_date
                }
            else:
                print(f"Invalid date format: {message}. No end date will be set.")
    elif end_choice == '3':
        count_input = input("Enter number of occurrences: ").strip()
        try:
            count = int(count_input)
            if count > 0:
                end_condition = {
                    'type': 'Count',
                    'value': count
                }
            else:
                print("Invalid count. No end condition will be set.")
        except ValueError:
            print("Invalid count. No end condition will be set.")

    return title, description, due_date, priority, tags, recurrence_type, interval, end_condition


def get_reminder_input() -> List[str]:
    """Get reminder settings input from user."""
    print("\nReminder Options:")
    print("1. At due time")
    print("2. 10 minutes before")
    print("3. 1 hour before")
    print("4. 1 day before")
    print("5. Multiple options")

    choice = input("Select reminder option (1-5): ").strip()

    if choice == '1':
        return ['AtDueTime']
    elif choice == '2':
        return ['10MinutesBefore']
    elif choice == '3':
        return ['1HourBefore']
    elif choice == '4':
        return ['1DayBefore']
    elif choice == '5':
        reminders = []
        print("Select multiple options (enter numbers separated by commas, e.g., '1,2,3'):")
        options = input().strip().split(',')
        option_map = {
            '1': 'AtDueTime',
            '2': '10MinutesBefore',
            '3': '1HourBefore',
            '4': '1DayBefore'
        }
        for opt in options:
            opt = opt.strip()
            if opt in option_map:
                reminders.append(option_map[opt])
        return reminders
    else:
        return []


def display_tasks(tasks: list):
    """Display all tasks with status indicators and scheduling information."""
    if not tasks:
        print("No tasks found.")
        return

    print(f"\nYOUR TASKS ({len(tasks)} total):")
    print("-" * 100)
    for i, task in enumerate(tasks, 1):
        status = "[x]" if task.is_complete else "[ ]"

        # Check for overdue and due today indicators
        overdue_indicator = ""
        if hasattr(task, 'is_overdue') and task.is_overdue():
            overdue_indicator = " *OVERDUE*"
        elif hasattr(task, 'is_due_today') and task.is_due_today():
            overdue_indicator = " *DUE TODAY*"

        print(f"{i:2d}. {status} {task.title}{overdue_indicator}")

        # Show if task is recurring
        if hasattr(task, 'is_recurring') and task.is_recurring:
            recurrence_info = task.recurrence_pattern
            if recurrence_info:
                recurrence_type = recurrence_info.get('type', 'Unknown')
                interval = recurrence_info.get('interval', 1)
                print(f"     🔄 Recurring: every {interval} {recurrence_type}")

                # Show end condition if exists
                end_condition = recurrence_info.get('end_condition', {})
                if end_condition:
                    end_type = end_condition.get('type', 'Unknown')
                    end_value = end_condition.get('value', 'Unknown')
                    print(f"     📅 Ends: {end_type} - {end_value}")

        if task.description:
            print(f"     Description: {task.description}")

        # Show due date if available
        if task.due_date:
            due_date_str = task.due_date.strftime('%Y-%m-%d %H:%M')
            print(f"     Due: {due_date_str}")

        # Show reminder settings if available
        if hasattr(task, 'reminder_settings') and task.reminder_settings:
            reminder_times = task.reminder_settings.reminder_times
            if reminder_times:
                print(f"     🔔 Reminders: {', '.join(reminder_times)}")
            triggered = getattr(task.reminder_settings, 'triggered', False)
            if triggered:
                print(f"     ✅ Reminder triggered")

        # Show priority and tags
        print(f"     Priority: {task.priority} | Tags: [{', '.join(task.tags) if task.tags else 'None'}]")
        print(f"     Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

    print("-" * 100)


def get_task_id_input(prompt: str = "Enter task ID: ") -> Optional[int]:
    """Get task ID input from user with validation."""
    try:
        task_id_input = input(prompt).strip()
        if not task_id_input:
            return None
        return int(task_id_input)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return None


def main_menu():
    """Main menu loop for the application with scheduling extensions."""
    task_list = TaskList()
    task_service = TaskService(task_list)
    reminder_service = ReminderService(task_list)

    # Start the reminder service in the background
    reminder_service.start_reminder_service()
    print("Reminder service started...")

    try:
        while True:
            display_menu()
            choice = input("Choose an option (1-12): ").strip()

            if choice == '1':
                # Add Basic Task
                title, description, due_date, priority, tags = get_task_input()

                success, message, task = task_service.add_task(
                    title, description,
                    due_date=due_date,
                    priority=priority,
                    tags=tags
                )
                print(message)

            elif choice == '2':
                # Add Recurring Task
                result = get_recurring_task_input()
                title, description, due_date, priority, tags, recurrence_type, interval, end_condition = result

                success, message, task = task_service.create_recurring_task(
                    title, description,
                    due_date=due_date,
                    priority=priority,
                    tags=tags,
                    recurrence_type=recurrence_type,
                    interval=interval,
                    end_condition=end_condition
                )
                print(message)

            elif choice == '3':
                # View All Tasks
                success, message, tasks = task_service.get_all_tasks()
                if success:
                    display_tasks(tasks)
                else:
                    print(message)

            elif choice == '4':
                # Search Tasks
                keyword = input("Enter keyword to search: ").strip()
                if keyword:
                    from src.services import search_tasks
                    success, message, matching_tasks = search_tasks(keyword, task_list)
                    if success:
                        display_tasks(matching_tasks)
                    else:
                        print(message)
                else:
                    print("Search keyword cannot be empty.")

            elif choice == '5':
                # Filter Tasks
                print("Filter options:")
                print("1. By Status (pending/completed)")
                print("2. By Priority (High/Medium/Low)")
                print("3. By Tag")
                print("4. By Recurring Status")
                print("5. By Due Date Range")
                print("6. Overdue Tasks")
                print("7. Tasks Due Today")
                print("8. Tasks with Reminders")
                print("9. Combined Filters")

                filter_choice = input("Choose filter option (1-9): ").strip()

                filters = {}

                if filter_choice == '1':
                    status = input("Enter status (pending/completed): ").strip().lower()
                    if status in ['pending', 'completed']:
                        filters['status'] = status
                    else:
                        print("Invalid status. Use 'pending' or 'completed'.")
                        continue
                elif filter_choice == '2':
                    priority = input("Enter priority (High/Medium/Low): ").strip().title()
                    if priority in ['High', 'Medium', 'Low']:
                        filters['priority'] = priority
                    else:
                        print("Invalid priority. Use 'High', 'Medium', or 'Low'.")
                        continue
                elif filter_choice == '3':
                    tag = input("Enter tag to filter by: ").strip()
                    if tag:
                        filters['tags'] = [tag]
                    else:
                        print("Tag cannot be empty.")
                        continue
                elif filter_choice == '4':
                    recurring_input = input("Show recurring tasks only? (y/N): ").strip().lower()
                    filters['is_recurring'] = recurring_input in ['y', 'yes']
                elif filter_choice == '5':
                    print("Enter date range (format: YYYY-MM-DD):")
                    start_date_str = input("Start date (optional, press Enter to skip): ").strip()
                    end_date_str = input("End date (optional, press Enter to skip): ").strip()

                    date_range = {}
                    if start_date_str:
                        success, message, start_date = validate_date_format(start_date_str)
                        if success:
                            date_range['start_date'] = start_date
                        else:
                            print(f"Invalid start date: {message}")
                            continue

                    if end_date_str:
                        success, message, end_date = validate_date_format(end_date_str)
                        if success:
                            date_range['end_date'] = end_date
                        else:
                            print(f"Invalid end date: {message}")
                            continue

                    if date_range:
                        filters['date_range'] = date_range
                elif filter_choice == '6':
                    filters['overdue'] = True
                elif filter_choice == '7':
                    filters['due_today'] = True
                elif filter_choice == '8':
                    has_reminders = input("Show tasks with reminders? (y/N): ").strip().lower()
                    filters['has_reminders'] = has_reminders in ['y', 'yes']
                elif filter_choice == '9':
                    # Combined filters
                    status = input("Enter status filter (pending/completed, or press Enter to skip): ").strip().lower()
                    if status in ['pending', 'completed']:
                        filters['status'] = status

                    priority = input("Enter priority filter (High/Medium/Low, or press Enter to skip): ").strip().title()
                    if priority in ['High', 'Medium', 'Low']:
                        filters['priority'] = priority

                    tag = input("Enter tag filter (or press Enter to skip): ").strip()
                    if tag:
                        filters['tags'] = [tag]

                    recurring_input = input("Filter by recurring status? (y/N): ").strip().lower()
                    if recurring_input in ['y', 'yes']:
                        filters['is_recurring'] = True
                    elif recurring_input == 'n':
                        filters['is_recurring'] = False

                    has_reminders = input("Filter by reminders? (y/N): ").strip().lower()
                    if has_reminders in ['y', 'yes']:
                        filters['has_reminders'] = True
                    elif has_reminders == 'n':
                        filters['has_reminders'] = False

                    is_overdue = input("Filter for overdue only? (y/N): ").strip().lower()
                    if is_overdue in ['y', 'yes']:
                        filters['overdue'] = True

                    is_due_today = input("Filter for due today only? (y/N): ").strip().lower()
                    if is_due_today in ['y', 'yes']:
                        filters['due_today'] = True

                # Apply filters
                if 'is_recurring' in filters or 'has_reminders' in filters:
                    # Use scheduling-specific filter
                    success, message, filtered_tasks = task_service.filter_tasks_by_scheduling(filters)
                else:
                    # Use general filter (import from original services)
                    from src.services import filter_tasks
                    success, message, filtered_tasks = filter_tasks(filters, task_list)

                if success:
                    display_tasks(filtered_tasks)
                else:
                    print(message)

            elif choice == '6':
                # Sort Tasks
                print("Sort options:")
                print("1. By Due Date")
                print("2. By Priority")
                print("3. By Title")
                print("4. By Creation Date")
                print("5. By Recurring Status")

                sort_choice = input("Choose sort option (1-5): ").strip()

                sort_by = ""
                if sort_choice == '1':
                    sort_by = "due_date"
                elif sort_choice == '2':
                    sort_by = "priority"
                elif sort_choice == '3':
                    sort_by = "title"
                elif sort_choice == '4':
                    sort_by = "created_at"
                elif sort_choice == '5':
                    sort_by = "is_recurring"
                else:
                    print("Invalid sort option.")
                    continue

                order = input("Sort order (asc/desc, default asc): ").strip().lower()
                ascending = True if order != 'desc' else False

                # Get all tasks to sort
                success, message, all_tasks = task_service.get_all_tasks()
                if success:
                    from src.services import sort_tasks
                    success, message, sorted_tasks = sort_tasks(all_tasks, sort_by, ascending)
                    if success:
                        display_tasks(sorted_tasks)
                    else:
                        print(message)
                else:
                    print(message)

            elif choice == '7':
                # Update Task
                task_id = get_task_id_input("Enter task ID to update: ")
                if task_id is None:
                    continue

                # Get current task to show existing values
                success, message, task = task_service.get_task_by_id(task_id)
                if not success:
                    print(message)
                    continue

                print(f"Current title: {task.title}")
                new_title = input(f"Enter new title (or press Enter to keep '{task.title}'): ").strip()
                new_title = new_title if new_title else task.title

                print(f"Current description: {task.description or 'None'}")
                new_description = input(f"Enter new description (or press Enter to keep current): ").strip()
                new_description = new_description if new_description != '' else task.description

                # Get current due date to show existing value
                current_due_date = task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'None'
                due_date_input = input(f"Enter new due date (format: YYYY-MM-DD or YYYY-MM-DD HH:MM, or press Enter to keep '{current_due_date}'): ").strip()
                new_due_date = task.due_date  # Default to current value
                if due_date_input:
                    if due_date_input.lower() != str(current_due_date).lower():
                        success, message, parsed_date = validate_date_format(due_date_input)
                        if success:
                            new_due_date = parsed_date
                        else:
                            print(f"Invalid date format: {message}. Keeping current due date.")
                            new_due_date = task.due_date
                elif due_date_input == '':  # If user pressed Enter, keep current value
                    new_due_date = task.due_date

                # Get current priority to show existing value
                current_priority = task.priority
                priority_input = input(f"Enter new priority (High/Medium/Low, or press Enter to keep '{current_priority}'): ").strip().title()
                new_priority = current_priority  # Default to current value
                if priority_input:
                    if priority_input != current_priority:
                        if priority_input in ["High", "Medium", "Low"]:
                            new_priority = priority_input
                        else:
                            print(f"Invalid priority: {priority_input}. Keeping current priority.")
                            new_priority = current_priority
                elif priority_input == '':  # If user pressed Enter, keep current value
                    new_priority = current_priority

                # Get current tags to show existing values
                current_tags = ', '.join(task.tags) if task.tags else 'None'
                tags_input = input(f"Enter new tags (comma-separated, or press Enter to keep '{current_tags}'): ").strip()
                new_tags = task.tags  # Default to current value
                if tags_input:
                    if tags_input != current_tags:
                        new_tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
                elif tags_input == '':  # If user pressed Enter, keep current value
                    new_tags = task.tags

                success, message, updated_task = task_service.update_task(
                    task_id, new_title, new_description,
                    due_date=new_due_date, priority=new_priority, tags=new_tags
                )
                print(message)

            elif choice == '8':
                # Update Recurring Task
                task_id = get_task_id_input("Enter recurring task ID to update: ")
                if task_id is None:
                    continue

                # Get current task to show existing values
                success, message, task = task_service.get_task_by_id(task_id)
                if not success:
                    print(message)
                    continue

                # Check if it's a recurring task
                if not task.is_recurring:
                    print(f"Task with ID {task_id} is not a recurring task.")
                    continue

                print(f"Current recurrence type: {task.recurrence_pattern.get('type', 'Not set')}")
                recurrence_type_input = input(f"Enter new recurrence type (daily/weekly/monthly, or press Enter to keep current): ").strip().lower()
                new_recurrence_type = None
                if recurrence_type_input:
                    if recurrence_type_input in ['daily', 'weekly', 'monthly']:
                        new_recurrence_type = recurrence_type_input
                    else:
                        print(f"Invalid recurrence type: {recurrence_type_input}. Keeping current value.")

                print(f"Current interval: {task.recurrence_pattern.get('interval', 'Not set')}")
                interval_input = input(f"Enter new interval (number of days/weeks/months, or press Enter to keep current): ").strip()
                new_interval = None
                if interval_input:
                    try:
                        new_interval = int(interval_input)
                        if new_interval <= 0:
                            print("Interval must be a positive integer. Keeping current value.")
                            new_interval = None
                    except ValueError:
                        print("Invalid interval. Keeping current value.")

                print(f"Current end condition: {task.recurrence_pattern.get('end_condition', 'Not set')}")
                update_end_condition = input("Update end condition? (y/N): ").strip().lower()
                new_end_condition = None
                if update_end_condition in ['y', 'yes']:
                    print("\nEnd Condition Options:")
                    print("1. No end date (indefinite)")
                    print("2. Specific date")
                    print("3. Number of occurrences")

                    end_choice = input("Select end condition (1-3): ").strip()
                    end_condition = {}

                    if end_choice == '2':
                        end_date_input = input("Enter end date (format: YYYY-MM-DD): ").strip()
                        if end_date_input:
                            success, message, parsed_date = validate_date_format(end_date_input)
                            if success:
                                end_condition = {
                                    'type': 'Date',
                                    'value': parsed_date
                                }
                            else:
                                print(f"Invalid date format: {message}. No end date will be set.")
                    elif end_choice == '3':
                        count_input = input("Enter number of occurrences: ").strip()
                        try:
                            count = int(count_input)
                            if count > 0:
                                end_condition = {
                                    'type': 'Count',
                                    'value': count
                                }
                            else:
                                print("Invalid count. No end condition will be set.")
                        except ValueError:
                            print("Invalid count. No end condition will be set.")

                    if end_condition:  # Only set if user provided a valid end condition
                        new_end_condition = end_condition

                success, message, updated_task = task_service.update_recurring_task(
                    task_id,
                    recurrence_type=new_recurrence_type,
                    interval=new_interval,
                    end_condition=new_end_condition
                )
                print(message)

            elif choice == '9':
                # Delete Task
                task_id = get_task_id_input("Enter task ID to delete: ")
                if task_id is None:
                    continue

                confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").strip().lower()
                if confirm in ['y', 'yes']:
                    success, message, deleted_task = task_service.delete_task(task_id)
                    print(message)
                else:
                    print("Deletion cancelled.")

            elif choice == '10':
                # Mark Task Complete/Incomplete
                task_id = get_task_id_input("Enter task ID to toggle status: ")
                if task_id is None:
                    continue

                success, message, updated_task = task_service.complete_task(task_id)
                print(message)

            elif choice == '11':
                # Set Task Reminders
                task_id = get_task_id_input("Enter task ID to set reminders: ")
                if task_id is None:
                    continue

                reminder_times = get_reminder_input()
                if reminder_times:
                    success, message = reminder_service.set_reminder_for_task(task_id, reminder_times)
                    print(message)
                else:
                    print("No valid reminder times selected.")

            elif choice == '12':
                # View Due Reminders
                due_reminders = reminder_service.get_due_reminders()
                if due_reminders:
                    print(f"\nDUE REMINDERS ({len(due_reminders)}):")
                    for reminder in due_reminders:
                        print(f"• Task ID {reminder['task_id']}: {reminder['task_title']}")
                        if reminder['due_time']:
                            print(f"  Due: {reminder['due_time'].strftime('%Y-%m-%d %H:%M')}")
                else:
                    print("No due reminders at this time.")

            elif choice == '13':
                # Exit
                print("Thank you for using the Todo Console App with Scheduling!")
                break

            else:
                print("Invalid option. Please choose 1-13.")

    finally:
        # Stop the reminder service when exiting
        reminder_service.stop_reminder_service()
        print("Reminder service stopped.")


if __name__ == "__main__":
    main_menu()