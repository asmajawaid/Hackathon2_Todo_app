import pytest
from src.models import Task
from src.services import add_task, get_all_tasks, toggle_task_status, update_task, delete_task


def test_add_task_with_valid_title_and_description():
    """Test add_task with valid title and description"""
    # Create a new TaskList for this test
    from src.models import TaskList
    task_list = TaskList()

    success, message, task = add_task("Test Title", "Test Description", task_list)

    assert success is True
    assert "added successfully" in message
    assert task is not None
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.is_complete is False
    assert task.id == 1


def test_add_task_with_valid_title_and_no_description():
    """Test add_task with valid title and no description"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, task = add_task("Test Title", None, task_list)

    assert success is True
    assert "added successfully" in message
    assert task is not None
    assert task.title == "Test Title"
    assert task.description is None
    assert task.id == 1


def test_add_task_with_empty_title_should_fail():
    """Test add_task with empty title (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, task = add_task("", None, task_list)

    assert success is False
    assert "Title cannot be empty" in message
    assert task is None


def test_add_task_with_whitespace_only_title_should_fail():
    """Test add_task with whitespace-only title (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, task = add_task("   ", None, task_list)

    assert success is False
    assert "Title cannot be empty" in message
    assert task is None


def test_add_task_with_title_exceeding_255_characters_should_fail():
    """Test add_task with title exceeding 255 characters (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    long_title = "x" * 256
    success, message, task = add_task(long_title, None, task_list)

    assert success is False
    assert "255 character limit" in message
    assert task is None


def test_add_task_with_description_exceeding_1000_characters_should_fail():
    """Test add_task with description exceeding 1000 characters (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    long_description = "x" * 1001
    success, message, task = add_task("Valid Title", long_description, task_list)

    assert success is False
    assert "1000 character limit" in message
    assert task is None


def test_add_task_with_valid_parameters_returning_correct_tuple_format():
    """Test add_task with valid parameters returning correct tuple format"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, task = add_task("Test Title", "Test Description", task_list)

    # Check return format
    assert isinstance(success, bool)
    assert isinstance(message, str)
    assert isinstance(task, Task) or task is None
    assert success is True
    assert task is not None
    assert task.title == "Test Title"


def test_get_all_tasks_returning_empty_list_when_no_tasks():
    """Test get_all_tasks returning empty list when no tasks"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, tasks = get_all_tasks(task_list)

    assert success is True
    assert "empty" in message.lower()
    assert tasks is not None
    assert len(tasks) == 0


def test_get_all_tasks_returning_tasks_with_correct_status():
    """Test get_all_tasks returning tasks with correct status"""
    from src.models import TaskList
    task_list = TaskList()

    # Add some tasks
    add_task("Task 1", "Description 1", task_list)
    add_task("Task 2", None, task_list)

    # Mark one as complete
    from src.services import toggle_task_status
    toggle_task_status(1, task_list)

    success, message, tasks = get_all_tasks(task_list)

    assert success is True
    assert "retrieved" in message.lower()
    assert tasks is not None
    assert len(tasks) == 2
    assert tasks[0].is_complete is True  # First task should be complete
    assert tasks[1].is_complete is False  # Second task should be incomplete


def test_get_all_tasks_returning_tasks_with_titles_and_descriptions():
    """Test get_all_tasks returning tasks with titles and descriptions"""
    from src.models import TaskList
    task_list = TaskList()

    # Add tasks with various descriptions
    add_task("Task 1", "Description 1", task_list)
    add_task("Task 2", None, task_list)

    success, message, tasks = get_all_tasks(task_list)

    assert success is True
    assert tasks is not None
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[0].description == "Description 1"
    assert tasks[1].title == "Task 2"
    assert tasks[1].description is None


def test_get_all_tasks_returning_correct_tuple_format():
    """Test get_all_tasks returning correct tuple format"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, tasks = get_all_tasks(task_list)

    assert isinstance(success, bool)
    assert isinstance(message, str)
    assert isinstance(tasks, list) or tasks is None
    assert success is True
    assert tasks is not None


def test_toggle_task_status_with_valid_task_id_incomplete_to_complete():
    """Test toggle_task_status with valid task ID (incomplete→complete)"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task
    add_task("Test Task", None, task_list)

    # Toggle status
    success, message, updated_task = toggle_task_status(1, task_list)

    assert success is True
    assert "complete" in message.lower()
    assert updated_task is not None
    assert updated_task.is_complete is True


def test_toggle_task_status_with_valid_task_id_complete_to_incomplete():
    """Test toggle_task_status with valid task ID (complete→incomplete)"""
    from src.models import TaskList
    task_list = TaskList()

    # Add and complete a task
    add_task("Test Task", None, task_list)
    toggle_task_status(1, task_list)  # Mark as complete

    # Toggle status again
    success, message, updated_task = toggle_task_status(1, task_list)

    assert success is True
    assert "incomplete" in message.lower()
    assert updated_task is not None
    assert updated_task.is_complete is False


def test_toggle_task_status_with_non_existent_task_id_should_fail():
    """Test toggle_task_status with non-existent task ID (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, updated_task = toggle_task_status(999, task_list)

    assert success is False
    assert "not found" in message.lower()
    assert updated_task is None


def test_toggle_task_status_returning_correct_tuple_format():
    """Test toggle_task_status returning correct tuple format"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task
    add_task("Test Task", None, task_list)

    # Toggle status
    success, message, task = toggle_task_status(1, task_list)

    assert isinstance(success, bool)
    assert isinstance(message, str)
    assert isinstance(task, Task) or task is None
    assert success is True
    assert task is not None


def test_toggle_task_status_with_multiple_toggles():
    """Test toggle_task_status with multiple toggles"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task
    add_task("Test Task", None, task_list)

    # Toggle status multiple times
    # Initial state: incomplete
    success, message, task = toggle_task_status(1, task_list)
    assert task.is_complete is True  # Now complete

    success, message, task = toggle_task_status(1, task_list)
    assert task.is_complete is False  # Back to incomplete

    success, message, task = toggle_task_status(1, task_list)
    assert task.is_complete is True  # Complete again


def test_update_task_with_new_title():
    """Test update_task with new title"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Old Title", "Old Description", task_list)

    # Update the task
    success, message, updated_task = update_task(1, "New Title", None, task_list)

    assert success is True
    assert "updated successfully" in message.lower()
    assert updated_task is not None
    assert updated_task.title == "New Title"
    assert updated_task.description == "Old Description"  # Should remain unchanged


def test_update_task_with_new_description():
    """Test update_task with new description"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Old Title", "Old Description", task_list)

    # Update the task
    success, message, updated_task = update_task(1, None, "New Description", task_list)

    assert success is True
    assert "updated successfully" in message.lower()
    assert updated_task is not None
    assert updated_task.title == "Old Title"  # Should remain unchanged
    assert updated_task.description == "New Description"


def test_update_task_with_both_title_and_description():
    """Test update_task with both title and description"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Old Title", "Old Description", task_list)

    # Update the task
    success, message, updated_task = update_task(1, "New Title", "New Description", task_list)

    assert success is True
    assert "updated successfully" in message.lower()
    assert updated_task is not None
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_with_non_existent_task_id_should_fail():
    """Test update_task with non-existent task ID (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, updated_task = update_task(999, "New Title", "New Description", task_list)

    assert success is False
    assert "not found" in message.lower()
    assert updated_task is None


def test_update_task_with_empty_title_should_fail():
    """Test update_task with empty title (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Old Title", "Old Description", task_list)

    success, message, updated_task = update_task(1, "", None, task_list)

    assert success is False
    assert "cannot be empty" in message.lower()
    assert updated_task is None


def test_update_task_with_title_exceeding_255_characters_should_fail():
    """Test update_task with title exceeding 255 characters (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Old Title", "Old Description", task_list)

    long_title = "x" * 256
    success, message, updated_task = update_task(1, long_title, None, task_list)

    assert success is False
    assert "255 character limit" in message.lower()
    assert updated_task is None


def test_update_task_with_description_exceeding_1000_characters_should_fail():
    """Test update_task with description exceeding 1000 characters (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Old Title", "Old Description", task_list)

    long_description = "x" * 1001
    success, message, updated_task = update_task(1, None, long_description, task_list)

    assert success is False
    assert "1000 character limit" in message.lower()
    assert updated_task is None


def test_delete_task_with_valid_task_id():
    """Test delete_task with valid task ID"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Test Task", "Test Description", task_list)

    # Delete the task
    success, message, deleted_task = delete_task(1, task_list)

    assert success is True
    assert "deleted successfully" in message.lower()
    assert deleted_task is not None
    assert deleted_task.title == "Test Task"
    assert len(task_list.tasks) == 0  # Task list should be empty now


def test_delete_task_with_non_existent_task_id_should_fail():
    """Test delete_task with non-existent task ID (should fail)"""
    from src.models import TaskList
    task_list = TaskList()

    success, message, deleted_task = delete_task(999, task_list)

    assert success is False
    assert "not found" in message.lower()
    assert deleted_task is None


def test_delete_task_returning_correct_tuple_format():
    """Test delete_task returning correct tuple format"""
    from src.models import TaskList
    task_list = TaskList()

    # Add a task first
    add_task("Test Task", None, task_list)

    # Delete the task
    success, message, task = delete_task(1, task_list)

    assert isinstance(success, bool)
    assert isinstance(message, str)
    assert isinstance(task, Task) or task is None
    assert success is True
    assert task is not None


def test_delete_task_from_multiple_tasks():
    """Test delete_task from multiple tasks"""
    from src.models import TaskList
    task_list = TaskList()

    # Add multiple tasks
    add_task("Task 1", None, task_list)
    add_task("Task 2", None, task_list)
    add_task("Task 3", None, task_list)

    # Delete the middle task
    success, message, deleted_task = delete_task(2, task_list)

    assert success is True
    assert deleted_task is not None
    assert deleted_task.title == "Task 2"
    assert len(task_list.tasks) == 2  # Should have 2 tasks left
    assert task_list.tasks[0].title == "Task 1"
    assert task_list.tasks[1].title == "Task 3"  # Should be renamed to Task 2 after deletion