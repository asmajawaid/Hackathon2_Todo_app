from typing import Tuple, Optional, List
from datetime import datetime
from src.models import Task, TaskList
from src.services import (add_task, get_all_tasks, update_task, delete_task, toggle_task_status,
                         validate_date_format, validate_priority, search_tasks, filter_tasks, sort_tasks)


def display_menu():
    """Display the main menu options"""
    print("\nTODO CONSOLE APP")
    print("================")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Search Tasks")
    print("4. Filter Tasks")
    print("5. Sort Tasks")
    print("6. Update Task")
    print("7. Delete Task")
    print("8. Mark Task Complete/Incomplete")
    print("9. Exit")
    print()


def get_task_input() -> Tuple[str, Optional[str], Optional[datetime], str, List[str]]:
    """Get task input from user"""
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
    if not priority_input:
        priority_input = "Medium"

    success, message = validate_priority(priority_input)
    if not success:
        print(f"Invalid priority: {message}. Using 'Medium' as default.")
        priority_input = "Medium"

    # Get tags
    tags_input = input("Enter tags (comma-separated, optional, press Enter to skip): ").strip()
    tags = []
    if tags_input:
        # Split tags by comma and clean them up
        tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()]

    return title, description, due_date, priority_input, tags


def display_tasks(tasks: list):
    """Display all tasks with status indicators and new fields"""
    if not tasks:
        print("No tasks found.")
        return

    print(f"\nYOUR TASKS ({len(tasks)} total):")
    print("-" * 80)
    for i, task in enumerate(tasks, 1):
        status = "[x]" if task.is_complete else "[ ]"

        # Check for overdue and due today indicators
        overdue_indicator = ""
        if task.is_overdue():
            overdue_indicator = " *OVERDUE*"
        elif task.is_due_today():
            overdue_indicator = " *DUE TODAY*"

        print(f"{i:2d}. {status} {task.title}{overdue_indicator}")

        if task.description:
            print(f"     Description: {task.description}")

        # Show due date if available
        if task.due_date:
            due_date_str = task.due_date.strftime('%Y-%m-%d %H:%M')
            print(f"     Due: {due_date_str}")

        # Show priority and tags
        print(f"     Priority: {task.priority} | Tags: [{', '.join(task.tags) if task.tags else 'None'}]")
        print(f"     Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")

    print("-" * 80)


def get_task_id_input(prompt: str = "Enter task ID: ") -> Optional[int]:
    """Get task ID input from user with validation"""
    try:
        task_id_input = input(prompt).strip()
        if not task_id_input:
            return None
        return int(task_id_input)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return None


def main_menu():
    """Main menu loop for the application"""
    task_list = TaskList()

    while True:
        display_menu()
        choice = input("Choose an option (1-9): ").strip()

        if choice == '1':
            # Add Task
            title, description, due_date, priority, tags = get_task_input()
            success, message, task = add_task(title, description, task_list, due_date=due_date, priority=priority, tags=tags)
            print(message)

        elif choice == '2':
            # View All Tasks
            success, message, tasks = get_all_tasks(task_list)
            if success:
                display_tasks(tasks)
            else:
                print(message)

        elif choice == '3':
            # Search Tasks
            keyword = input("Enter keyword to search: ").strip()
            if keyword:
                success, message, matching_tasks = search_tasks(keyword, task_list)
                if success:
                    display_tasks(matching_tasks)
                else:
                    print(message)
            else:
                print("Search keyword cannot be empty.")

        elif choice == '4':
            # Filter Tasks
            print("Filter options:")
            print("1. By Status (pending/completed)")
            print("2. By Priority (High/Medium/Low)")
            print("3. By Tag")
            print("4. By Due Date Range")
            print("5. Overdue Tasks")
            print("6. Tasks Due Today")
            print("7. Combined Filters")

            filter_choice = input("Choose filter option (1-7): ").strip()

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
            elif filter_choice == '5':
                filters['overdue'] = True
            elif filter_choice == '6':
                filters['due_today'] = True
            elif filter_choice == '7':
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

                is_overdue = input("Filter for overdue only? (y/N): ").strip().lower()
                if is_overdue in ['y', 'yes']:
                    filters['overdue'] = True

                is_due_today = input("Filter for due today only? (y/N): ").strip().lower()
                if is_due_today in ['y', 'yes']:
                    filters['due_today'] = True

            # Apply filters
            success, message, filtered_tasks = filter_tasks(filters, task_list)
            if success:
                display_tasks(filtered_tasks)
            else:
                print(message)

        elif choice == '5':
            # Sort Tasks
            print("Sort options:")
            print("1. By Due Date")
            print("2. By Priority")
            print("3. By Title")
            print("4. By Creation Date")

            sort_choice = input("Choose sort option (1-4): ").strip()

            sort_by = ""
            if sort_choice == '1':
                sort_by = "due_date"
            elif sort_choice == '2':
                sort_by = "priority"
            elif sort_choice == '3':
                sort_by = "title"
            elif sort_choice == '4':
                sort_by = "created_at"
            else:
                print("Invalid sort option.")
                continue

            order = input("Sort order (asc/desc, default asc): ").strip().lower()
            ascending = True if order != 'desc' else False

            # Get all tasks to sort
            success, message, all_tasks = get_all_tasks(task_list)
            if success:
                success, message, sorted_tasks = sort_tasks(all_tasks, sort_by, ascending)
                if success:
                    display_tasks(sorted_tasks)
                else:
                    print(message)
            else:
                print(message)

        elif choice == '6':
            # Update Task
            task_id = get_task_id_input("Enter task ID to update: ")
            if task_id is None:
                continue

            # Get current task to show existing values
            task = task_list.get_task_by_id(task_id)
            if task is None:
                print(f"Task with ID {task_id} not found.")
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
                if due_date_input.lower() != current_due_date.lower():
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
                    success, message = validate_priority(priority_input)
                    if success:
                        new_priority = priority_input
                    else:
                        print(f"Invalid priority: {message}. Keeping current priority.")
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

            success, message, updated_task = update_task(task_id, new_title, new_description, task_list, due_date=new_due_date, priority=new_priority, tags=new_tags)
            print(message)

        elif choice == '7':
            # Delete Task
            task_id = get_task_id_input("Enter task ID to delete: ")
            if task_id is None:
                continue

            confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                success, message, deleted_task = delete_task(task_id, task_list)
                print(message)
            else:
                print("Deletion cancelled.")

        elif choice == '8':
            # Mark Task Complete/Incomplete
            task_id = get_task_id_input("Enter task ID to toggle status: ")
            if task_id is None:
                continue

            success, message, updated_task = toggle_task_status(task_id, task_list)
            print(message)

        elif choice == '9':
            # Exit
            print("Thank you for using the Todo Console App!")
            break

        else:
            print("Invalid option. Please choose 1-9.")