"""Unit tests for Task model and related models in the Todo Console Application."""

import pytest
from datetime import datetime
from src.models import Task, ReminderSettings


class TestReminderSettings:
    """Test cases for the ReminderSettings model."""

    def test_create_reminder_settings_basic(self):
        """Test creating a basic ReminderSettings with minimal properties."""
        settings = ReminderSettings(reminder_times=[])
        assert settings.reminder_times == []
        assert settings.triggered is False

    def test_create_reminder_settings_with_times(self):
        """Test creating ReminderSettings with specific reminder times."""
        times = ['AtDueTime', '10MinutesBefore']
        settings = ReminderSettings(reminder_times=times)
        assert settings.reminder_times == times
        assert settings.triggered is False

    def test_create_reminder_settings_with_triggered(self):
        """Test creating ReminderSettings with triggered status."""
        settings = ReminderSettings(
            reminder_times=['1HourBefore'],
            triggered=True
        )
        assert settings.reminder_times == ['1HourBefore']
        assert settings.triggered is True

    def test_reminder_settings_validation_valid_times(self):
        """Test that valid reminder times are accepted."""
        valid_times = ["AtDueTime", "10MinutesBefore", "1HourBefore", "1DayBefore"]
        settings = ReminderSettings(reminder_times=valid_times)
        assert settings.reminder_times == valid_times

    def test_reminder_settings_validation_invalid_time(self):
        """Test that invalid reminder times raise ValueError."""
        invalid_times = ["AtDueTime", "InvalidTime"]
        with pytest.raises(ValueError, match="Invalid reminder time"):
            ReminderSettings(reminder_times=invalid_times)

    def test_reminder_settings_validation_multiple_invalid_times(self):
        """Test that multiple invalid reminder times raise ValueError."""
        invalid_times = ["InvalidTime1", "InvalidTime2"]
        with pytest.raises(ValueError, match="Invalid reminder time"):
            ReminderSettings(reminder_times=invalid_times)


class TestTask:
    """Test cases for the Task model with scheduling extensions."""

    def test_create_task_with_default_scheduling_properties(self):
        """Test creating a task with default scheduling properties."""
        task = Task(
            id=1,
            title="Test Task"
        )
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.is_recurring is False
        assert task.recurrence_pattern == {}
        assert task.reminder_settings is not None
        assert task.reminder_settings.reminder_times == []

    def test_create_task_with_scheduling_properties(self):
        """Test creating a task with scheduling properties."""
        reminder_settings = ReminderSettings(reminder_times=['10MinutesBefore'])
        task = Task(
            id=1,
            title="Test Recurring Task",
            is_recurring=True,
            recurrence_pattern={'type': 'daily', 'interval': 1},
            reminder_settings=reminder_settings
        )
        assert task.id == 1
        assert task.title == "Test Recurring Task"
        assert task.is_recurring is True
        assert task.recurrence_pattern == {'type': 'daily', 'interval': 1}
        assert task.reminder_settings == reminder_settings

    def test_task_validation_title_required(self):
        """Test that creating a task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            Task(
                id=1,
                title=""
            )

    def test_task_validation_title_too_long(self):
        """Test that creating a task with title exceeding 255 chars raises ValueError."""
        long_title = "A" * 256
        with pytest.raises(ValueError, match="Title exceeds 255 character limit"):
            Task(
                id=1,
                title=long_title
            )

    def test_task_validation_description_too_long(self):
        """Test that creating a task with description exceeding 1000 chars raises ValueError."""
        long_description = "A" * 1001
        with pytest.raises(ValueError, match="Description exceeds 1000 character limit"):
            Task(
                id=1,
                title="Test Task",
                description=long_description
            )

    def test_task_validation_invalid_priority(self):
        """Test that creating a task with invalid priority raises ValueError."""
        with pytest.raises(ValueError, match="Priority must be one of: High, Medium, Low"):
            Task(
                id=1,
                title="Test Task",
                priority="Invalid"
            )