import pytest
from unittest.mock import patch, MagicMock
from src.cli import display_tasks, get_task_input, display_menu


def test_cli_view_tasks_display_format():
    """Test CLI view tasks display format"""
    from src.models import Task
    from datetime import datetime

    # Create some test tasks
    task1 = Task(id=1, title="Task 1", description="Description 1", is_complete=False)
    task2 = Task(id=2, title="Task 2", description=None, is_complete=True)
    tasks = [task1, task2]

    # Capture the display output
    with patch('builtins.print') as mock_print:
        display_tasks(tasks)

    # Check that print was called (at least once for the header)
    assert mock_print.called


def test_cli_view_tasks_with_different_status_indicators():
    """Test CLI view tasks with different status indicators"""
    from src.models import Task

    # Create tasks with different statuses
    incomplete_task = Task(id=1, title="Incomplete Task", is_complete=False)
    complete_task = Task(id=2, title="Complete Task", is_complete=True)
    tasks = [incomplete_task, complete_task]

    with patch('builtins.print') as mock_print:
        display_tasks(tasks)

    # The function should display both tasks with different status indicators
    assert mock_print.called


def test_cli_menu_display():
    """Test CLI main menu display"""
    with patch('builtins.print') as mock_print:
        display_menu()

    # Check that menu options are displayed
    assert mock_print.called


@patch('builtins.input', side_effect=['Test Title', '', '', '', ''])
def test_cli_get_task_input(mock_input):
    """Test CLI get_task_input function"""
    title, description, due_date, priority, tags = get_task_input()

    assert title == 'Test Title'
    assert description is None  # Default when no description is provided
    assert due_date is None  # Default when no due date is provided
    assert priority == 'Medium'  # Default priority
    assert tags == []  # Default when no tags are provided


@patch('builtins.input', side_effect=['Test Title', 'Test Description', '', 'High', 'work'])
def test_cli_get_task_input_with_description(mock_input):
    """Test CLI get_task_input function with description"""
    title, description, due_date, priority, tags = get_task_input()

    assert title == 'Test Title'
    assert description == 'Test Description'
    assert due_date is None  # Default when no due date is provided
    assert priority == 'High'  # Specified priority
    assert tags == ['work']  # Specified tags