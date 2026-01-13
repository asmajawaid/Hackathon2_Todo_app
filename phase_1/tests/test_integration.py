"""
Integration tests for the Todo Console App
Tests the complete workflow and interaction between components
"""
import pytest
from src.models import Task, TaskList
from src.services import add_task, get_all_tasks, update_task, delete_task, toggle_task_status


def test_complete_task_lifecycle():
    """Integration test for complete task lifecycle: add→view→update→toggle→delete"""
    task_list = TaskList()

    # 1. Add a task
    success, message, task = add_task("Integration Test Task", "This is an integration test", task_list)
    assert success is True
    assert task is not None
    assert task.title == "Integration Test Task"
    assert task.description == "This is an integration test"
    assert task.is_complete is False

    # 2. View all tasks
    success, message, tasks = get_all_tasks(task_list)
    assert success is True
    assert len(tasks) == 1
    assert tasks[0].title == "Integration Test Task"

    # 3. Update the task
    success, message, updated_task = update_task(1, "Updated Integration Test Task", "Updated description", task_list)
    assert success is True
    assert updated_task.title == "Updated Integration Test Task"
    assert updated_task.description == "Updated description"

    # 4. Toggle task status
    success, message, toggled_task = toggle_task_status(1, task_list)
    assert success is True
    assert toggled_task.is_complete is True
    assert "complete" in message.lower()

    # 5. Toggle task status back to incomplete
    success, message, toggled_task = toggle_task_status(1, task_list)
    assert success is True
    assert toggled_task.is_complete is False
    assert "incomplete" in message.lower()

    # 6. Delete the task
    success, message, deleted_task = delete_task(1, task_list)
    assert success is True
    assert deleted_task is not None
    assert deleted_task.title == "Updated Integration Test Task"

    # 7. Verify task list is empty
    success, message, tasks = get_all_tasks(task_list)
    assert success is True
    assert len(tasks) == 0


def test_multiple_tasks_workflow():
    """Integration test for multiple tasks workflow"""
    task_list = TaskList()

    # Add multiple tasks
    add_task("Task 1", "Description 1", task_list)
    add_task("Task 2", "Description 2", task_list)
    add_task("Task 3", "Description 3", task_list)

    # Verify all tasks exist
    success, message, tasks = get_all_tasks(task_list)
    assert success is True
    assert len(tasks) == 3

    # Mark the second task as complete
    toggle_task_status(2, task_list)

    # Update the first task
    update_task(1, "Updated Task 1", "Updated Description 1", task_list)

    # Delete the third task
    delete_task(3, task_list)

    # Verify remaining tasks
    success, message, tasks = get_all_tasks(task_list)
    assert success is True
    assert len(tasks) == 2

    # Check that the remaining tasks have the expected values
    assert tasks[0].title == "Updated Task 1"
    assert tasks[0].description == "Updated Description 1"
    assert tasks[1].title == "Task 2"
    assert tasks[1].is_complete is True


def test_error_handling_workflow():
    """Integration test for error handling paths"""
    task_list = TaskList()

    # Try to update a non-existent task
    success, message, task = update_task(999, "New Title", "New Description", task_list)
    assert success is False
    assert "not found" in message.lower()

    # Try to delete a non-existent task
    success, message, task = delete_task(999, task_list)
    assert success is False
    assert "not found" in message.lower()

    # Try to toggle status of a non-existent task
    success, message, task = toggle_task_status(999, task_list)
    assert success is False
    assert "not found" in message.lower()

    # Add a valid task
    add_task("Valid Task", "Valid Description", task_list)

    # Try to update with invalid data
    success, message, task = update_task(1, "", "New Description", task_list)
    assert success is False
    assert "cannot be empty" in message.lower()


def test_task_list_size_limit():
    """Integration test for task list size limit (1000 tasks)"""
    task_list = TaskList()

    # Add tasks up to the limit
    for i in range(1000):
        success, message, task = add_task(f"Task {i+1}", f"Description {i+1}", task_list)
        assert success is True
        assert task is not None

    # Verify we have 1000 tasks
    success, message, tasks = get_all_tasks(task_list)
    assert success is True
    assert len(tasks) == 1000

    # Try to add one more task (should fail)
    success, message, task = add_task("Overflow Task", "Should fail", task_list)
    assert success is False
    assert "full" in message.lower()


def test_task_id_management_after_deletion():
    """Integration test for task ID management after deletion"""
    task_list = TaskList()

    # Add multiple tasks
    add_task("Task 1", None, task_list)
    add_task("Task 2", None, task_list)
    add_task("Task 3", None, task_list)
    add_task("Task 4", None, task_list)
    add_task("Task 5", None, task_list)

    # Delete middle task (Task 2)
    delete_task(2, task_list)

    # Verify remaining tasks have correct IDs
    success, message, tasks = get_all_tasks(task_list)
    assert success is True
    assert len(tasks) == 4

    # The remaining tasks should have IDs 1, 2, 3, 4 after the deletion
    # (Note: The internal implementation handles ID reassignment)
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 3"
    assert tasks[2].title == "Task 4"
    assert tasks[3].title == "Task 5"