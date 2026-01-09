"""Unit tests for ReminderService in the Todo Console Application."""

import pytest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch
from src.services.reminder_service import ReminderService
from src.models import Task, TaskList, ReminderSettings


class TestReminderService:
    """Test cases for the ReminderService."""

    def test_create_reminder_service(self):
        """Test creating a ReminderService."""
        task_list = Mock()
        service = ReminderService(task_list)
        assert service.task_list == task_list
        assert service.running is False

    def test_set_reminder_for_task_valid_times(self):
        """Test setting valid reminder times for a task."""
        task_list = TaskList()
        service = ReminderService(task_list)

        # Add a test task
        task = Task(
            id=1,
            title="Test Task",
            due_date=datetime.now() + timedelta(hours=2)
        )
        task_list.add_task(task)

        # Set reminders for the task
        reminder_times = ['1HourBefore', '10MinutesBefore']
        success, message = service.set_reminder_for_task(1, reminder_times)

        assert success is True
        assert "Reminders set for task" in message

        # Check that the task has the correct reminder settings
        retrieved_task = task_list.get_task_by_id(1)
        assert retrieved_task.reminder_settings.reminder_times == reminder_times
        assert retrieved_task.reminder_settings.triggered is False

    def test_set_reminder_for_task_invalid_times(self):
        """Test setting invalid reminder times for a task."""
        task_list = TaskList()
        service = ReminderService(task_list)

        # Add a test task
        task = Task(
            id=1,
            title="Test Task"
        )
        task_list.add_task(task)

        # Try to set invalid reminder times
        reminder_times = ['InvalidTime', '1HourBefore']
        success, message = service.set_reminder_for_task(1, reminder_times)

        assert success is False
        assert "Invalid reminder times" in message

    def test_set_reminder_for_nonexistent_task(self):
        """Test setting reminders for a task that doesn't exist."""
        task_list = TaskList()
        service = ReminderService(task_list)

        # Try to set reminders for a task that doesn't exist
        reminder_times = ['1HourBefore']
        success, message = service.set_reminder_for_task(999, reminder_times)

        assert success is False
        assert "not found" in message

    def test_get_due_reminders_no_tasks(self):
        """Test getting due reminders when there are no tasks."""
        task_list = TaskList()
        service = ReminderService(task_list)

        due_reminders = service.get_due_reminders()
        assert due_reminders == []

    def test_calculate_reminder_time_at_due_time(self):
        """Test calculating reminder time for 'AtDueTime'."""
        task_list = Mock()
        service = ReminderService(task_list)

        due_date = datetime(2024, 1, 15, 10, 0)
        result = service._calculate_reminder_time(due_date, 'AtDueTime')
        assert result == due_date

    def test_calculate_reminder_time_10_minutes_before(self):
        """Test calculating reminder time for '10MinutesBefore'."""
        task_list = Mock()
        service = ReminderService(task_list)

        due_date = datetime(2024, 1, 15, 10, 0)
        expected = due_date - timedelta(minutes=10)
        result = service._calculate_reminder_time(due_date, '10MinutesBefore')
        assert result == expected

    def test_calculate_reminder_time_1_hour_before(self):
        """Test calculating reminder time for '1HourBefore'."""
        task_list = Mock()
        service = ReminderService(task_list)

        due_date = datetime(2024, 1, 15, 10, 0)
        expected = due_date - timedelta(hours=1)
        result = service._calculate_reminder_time(due_date, '1HourBefore')
        assert result == expected

    def test_calculate_reminder_time_1_day_before(self):
        """Test calculating reminder time for '1DayBefore'."""
        task_list = Mock()
        service = ReminderService(task_list)

        due_date = datetime(2024, 1, 15, 10, 0)
        expected = due_date - timedelta(days=1)
        result = service._calculate_reminder_time(due_date, '1DayBefore')
        assert result == expected

    def test_calculate_reminder_time_invalid_time(self):
        """Test calculating reminder time for invalid time option."""
        task_list = Mock()
        service = ReminderService(task_list)

        due_date = datetime(2024, 1, 15, 10, 0)
        # Should default to due time for invalid option
        result = service._calculate_reminder_time(due_date, 'InvalidTime')
        assert result == due_date

    def test_is_reminder_due_no_reminder_settings(self):
        """Test that task with no reminder settings is not due."""
        task_list = Mock()
        service = ReminderService(task_list)

        task = Task(
            id=1,
            title="Test Task",
            reminder_settings=None
        )

        result = service._is_reminder_due(task, datetime.now())
        assert result is False

    def test_is_reminder_due_no_due_date(self):
        """Test that task with no due date is not due."""
        task_list = Mock()
        service = ReminderService(task_list)

        task = Task(
            id=1,
            title="Test Task",
            due_date=None,
            reminder_settings=ReminderSettings(reminder_times=['1HourBefore'])
        )

        result = service._is_reminder_due(task, datetime.now())
        assert result is False

    def test_is_reminder_due_already_triggered(self):
        """Test that already triggered reminder is not due."""
        task_list = Mock()
        service = ReminderService(task_list)

        task = Task(
            id=1,
            title="Test Task",
            due_date=datetime.now(),
            reminder_settings=ReminderSettings(reminder_times=['AtDueTime'], triggered=True)
        )

        result = service._is_reminder_due(task, datetime.now())
        assert result is False

    def test_is_reminder_due_completed_task(self):
        """Test that completed task with due reminder is not due."""
        task_list = Mock()
        service = ReminderService(task_list)

        task = Task(
            id=1,
            title="Test Task",
            due_date=datetime.now(),
            is_complete=True,
            reminder_settings=ReminderSettings(reminder_times=['AtDueTime'], triggered=False)
        )

        result = service._is_reminder_due(task, datetime.now())
        assert result is False

    def test_is_reminder_due_not_yet_due(self):
        """Test that task with reminder not yet due returns False."""
        task_list = Mock()
        service = ReminderService(task_list)

        # Set due date to 2 hours from now
        due_date = datetime.now() + timedelta(hours=2)
        task = Task(
            id=1,
            title="Test Task",
            due_date=due_date,
            is_complete=False,
            reminder_settings=ReminderSettings(reminder_times=['1HourBefore'], triggered=False)
        )

        # Current time is 30 minutes before due date, so 1-hour reminder is not due yet
        current_time = datetime.now() + timedelta(minutes=90)  # 90 minutes before due date
        result = service._is_reminder_due(task, current_time)
        assert result is False

    def test_is_reminder_due_at_due_time(self):
        """Test that task with reminder at due time is due."""
        task_list = Mock()
        service = ReminderService(task_list)

        # Set due date to 10 minutes ago
        due_date = datetime.now() - timedelta(minutes=10)
        task = Task(
            id=1,
            title="Test Task",
            due_date=due_date,
            is_complete=False,
            reminder_settings=ReminderSettings(reminder_times=['AtDueTime'], triggered=False)
        )

        # Current time is after due date
        current_time = datetime.now()
        result = service._is_reminder_due(task, current_time)
        assert result is True

    def test_is_reminder_due_before_due_time(self):
        """Test that task with reminder before due time is due."""
        task_list = Mock()
        service = ReminderService(task_list)

        # Set due date to now
        due_date = datetime.now()
        task = Task(
            id=1,
            title="Test Task",
            due_date=due_date,
            is_complete=False,
            reminder_settings=ReminderSettings(reminder_times=['10MinutesBefore'], triggered=False)
        )

        # The reminder should have triggered 10 minutes ago, so it's due now
        current_time = datetime.now()
        result = service._is_reminder_due(task, current_time)
        assert result is True