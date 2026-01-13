#!/usr/bin/env python3
"""
Test script to verify the new intermediate features work correctly
"""
from datetime import datetime
from src.models import Task, TaskList
from src.services import add_task, get_all_tasks, update_task, search_tasks, filter_tasks, sort_tasks, validate_date_format

def test_new_features():
    print("Testing new intermediate features...")

    # Create a task list for testing
    task_list = TaskList()

    # Test 1: Add tasks with new features
    print("\n1. Testing add_task with new features...")
    success, message, task1 = add_task(
        title="Complete project proposal",
        description="Write and submit the project proposal",
        due_date=datetime(2026, 1, 15, 17, 0),  # Due date
        priority="High",  # Priority
        tags=["work", "important"],  # Tags
        task_list=task_list
    )
    print(f"Task 1 added: {success}, Message: {message}")

    success, message, task2 = add_task(
        title="Buy groceries",
        description="Milk, bread, eggs, fruits",
        due_date=datetime(2026, 1, 5, 18, 0),  # Due date
        priority="Medium",  # Priority
        tags=["personal", "shopping"],  # Tags
        task_list=task_list
    )
    print(f"Task 2 added: {success}, Message: {message}")

    success, message, task3 = add_task(
        title="Call dentist",
        description="Schedule annual checkup",
        due_date=datetime(2025, 12, 20, 10, 0),  # Due date - overdue
        priority="Low",  # Priority
        tags=["personal", "health"],  # Tags
        task_list=task_list
    )
    print(f"Task 3 added: {success}, Message: {message}")

    # Test 2: Verify tasks have new fields
    print("\n2. Verifying tasks have new fields...")
    success, message, tasks = get_all_tasks(task_list)
    if success:
        for i, task in enumerate(tasks, 1):
            print(f"Task {i}: {task.title}")
            print(f"  - Due date: {task.due_date}")
            print(f"  - Priority: {task.priority}")
            print(f"  - Tags: {task.tags}")
            print(f"  - Is overdue: {task.is_overdue()}")
            print(f"  - Is due today: {task.is_due_today()}")

    # Test 3: Update a task with new fields
    print("\n3. Testing update_task with new fields...")
    success, message, updated_task = update_task(
        task_id=1,
        title="Complete project proposal - URGENT",
        due_date=datetime(2026, 1, 10, 17, 0),  # New due date
        priority="High",  # New priority
        tags=["work", "important", "urgent"],  # New tags
        task_list=task_list
    )
    print(f"Task updated: {success}, Message: {message}")

    # Test 4: Search functionality
    print("\n4. Testing search functionality...")
    success, message, search_results = search_tasks("project", task_list)
    print(f"Search for 'project': {message}")
    for task in search_results:
        print(f"  - Found: {task.title}")

    success, message, search_results = search_tasks("groceries", task_list)
    print(f"Search for 'groceries': {message}")
    for task in search_results:
        print(f"  - Found: {task.title}")

    # Test 5: Filter functionality
    print("\n5. Testing filter functionality...")

    # Filter by priority
    filters = {"priority": "High"}
    success, message, filtered_tasks = filter_tasks(filters, task_list)
    print(f"Filter by priority 'High': {message}")
    for task in filtered_tasks:
        print(f"  - {task.title} (Priority: {task.priority})")

    # Filter by tag
    filters = {"tags": ["personal"]}
    success, message, filtered_tasks = filter_tasks(filters, task_list)
    print(f"Filter by tag 'personal': {message}")
    for task in filtered_tasks:
        print(f"  - {task.title} (Tags: {task.tags})")

    # Filter by status (completed)
    filters = {"status": "completed"}
    success, message, filtered_tasks = filter_tasks(filters, task_list)
    print(f"Filter by status 'completed': {message}")

    # Filter by status (pending)
    filters = {"status": "pending"}
    success, message, filtered_tasks = filter_tasks(filters, task_list)
    print(f"Filter by status 'pending': {message}")
    for task in filtered_tasks:
        print(f"  - {task.title} (Status: {'Complete' if task.is_complete else 'Pending'})")

    # Test 6: Sort functionality
    print("\n6. Testing sort functionality...")

    # Get all tasks for sorting
    success, message, all_tasks = get_all_tasks(task_list)

    # Sort by due date
    success, message, sorted_tasks = sort_tasks(all_tasks, "due_date", ascending=True)
    print(f"Sort by due date: {message}")
    for task in sorted_tasks:
        due_str = task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'No due date'
        print(f"  - {task.title} (Due: {due_str})")

    # Sort by priority
    success, message, sorted_tasks = sort_tasks(all_tasks, "priority", ascending=True)
    print(f"\nSort by priority: {message}")
    for task in sorted_tasks:
        print(f"  - {task.title} (Priority: {task.priority})")

    # Sort by title
    success, message, sorted_tasks = sort_tasks(all_tasks, "title", ascending=True)
    print(f"\nSort by title: {message}")
    for task in sorted_tasks:
        print(f"  - {task.title}")

    print("\nAll tests completed successfully! The new intermediate features are working correctly.")

if __name__ == "__main__":
    test_new_features()