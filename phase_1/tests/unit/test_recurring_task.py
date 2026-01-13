"""Unit tests for RecurringTask model in the Todo Console Application."""

import pytest
from datetime import datetime
from src.models.recurring_task import RecurringTask, RecurrencePattern, EndCondition, RecurrenceType, EndConditionType


class TestRecurringTask:
    """Test cases for the RecurringTask model."""

    def test_create_basic_recurring_task(self):
        """Test creating a basic recurring task with minimal properties."""
        task = RecurringTask(
            id=1,
            title="Test Task"
        )
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.is_complete is False
        assert task.priority == "Medium"
        assert task.tags == []
        assert task.recurrence_pattern is None

    def test_create_recurring_task_with_all_properties(self):
        """Test creating a recurring task with all properties."""
        recurrence_pattern = RecurrencePattern(
            type=RecurrenceType.DAILY,
            interval=1
        )

        task = RecurringTask(
            id=1,
            title="Test Recurring Task",
            description="A test recurring task",
            due_date=datetime(2024, 1, 1, 10, 0),
            priority="High",
            tags=["test", "recurring"],
            recurrence_pattern=recurrence_pattern,
            reminder_settings={"reminder_times": ["10MinutesBefore"], "triggered": False}
        )

        assert task.id == 1
        assert task.title == "Test Recurring Task"
        assert task.description == "A test recurring task"
        assert task.due_date == datetime(2024, 1, 1, 10, 0)
        assert task.priority == "High"
        assert task.tags == ["test", "recurring"]
        assert task.recurrence_pattern == recurrence_pattern
        assert task.reminder_settings == {"reminder_times": ["10MinutesBefore"], "triggered": False}

    def test_recurring_task_validation_title_required(self):
        """Test that creating a recurring task with empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            RecurringTask(
                id=1,
                title=""
            )

    def test_recurring_task_validation_title_too_long(self):
        """Test that creating a recurring task with title exceeding 255 chars raises ValueError."""
        long_title = "A" * 256
        with pytest.raises(ValueError, match="Title exceeds 255 character limit"):
            RecurringTask(
                id=1,
                title=long_title
            )

    def test_recurring_task_validation_description_too_long(self):
        """Test that creating a recurring task with description exceeding 1000 chars raises ValueError."""
        long_description = "A" * 1001
        with pytest.raises(ValueError, match="Description exceeds 1000 character limit"):
            RecurringTask(
                id=1,
                title="Test Task",
                description=long_description
            )

    def test_recurring_task_validation_invalid_priority(self):
        """Test that creating a recurring task with invalid priority raises ValueError."""
        with pytest.raises(ValueError, match="Priority must be one of: High, Medium, Low"):
            RecurringTask(
                id=1,
                title="Test Task",
                priority="Invalid"
            )

    def test_recurring_task_validation_invalid_recurrence_pattern(self):
        """Test that creating a recurring task with invalid recurrence pattern raises ValueError."""
        with pytest.raises(ValueError, match="Recurrence pattern must be a RecurrencePattern instance"):
            RecurringTask(
                id=1,
                title="Test Task",
                recurrence_pattern="invalid"
            )


class TestRecurrencePattern:
    """Test cases for the RecurrencePattern model."""

    def test_create_recurrence_pattern_daily(self):
        """Test creating a daily recurrence pattern."""
        pattern = RecurrencePattern(
            type=RecurrenceType.DAILY,
            interval=2
        )
        assert pattern.type == RecurrenceType.DAILY
        assert pattern.interval == 2
        assert pattern.end_condition is None

    def test_create_recurrence_pattern_weekly(self):
        """Test creating a weekly recurrence pattern."""
        pattern = RecurrencePattern(
            type=RecurrenceType.WEEKLY,
            interval=1
        )
        assert pattern.type == RecurrenceType.WEEKLY
        assert pattern.interval == 1

    def test_create_recurrence_pattern_monthly(self):
        """Test creating a monthly recurrence pattern."""
        pattern = RecurrencePattern(
            type=RecurrenceType.MONTHLY,
            interval=3
        )
        assert pattern.type == RecurrenceType.MONTHLY
        assert pattern.interval == 3

    def test_recurrence_pattern_validation_invalid_type(self):
        """Test that creating a recurrence pattern with invalid type raises ValueError."""
        with pytest.raises(ValueError, match="Invalid recurrence type"):
            RecurrencePattern(
                type="invalid",
                interval=1
            )

    def test_recurrence_pattern_validation_invalid_interval(self):
        """Test that creating a recurrence pattern with invalid interval raises ValueError."""
        with pytest.raises(ValueError, match="Interval must be a positive integer"):
            RecurrencePattern(
                type=RecurrenceType.DAILY,
                interval=0
            )

    def test_recurrence_pattern_validation_negative_interval(self):
        """Test that creating a recurrence pattern with negative interval raises ValueError."""
        with pytest.raises(ValueError, match="Interval must be a positive integer"):
            RecurrencePattern(
                type=RecurrenceType.DAILY,
                interval=-1
            )

    def test_recurrence_pattern_validation_invalid_end_condition(self):
        """Test that creating a recurrence pattern with invalid end condition raises ValueError."""
        with pytest.raises(ValueError, match="End condition must be an EndCondition instance"):
            RecurrencePattern(
                type=RecurrenceType.DAILY,
                interval=1,
                end_condition="invalid"
            )


class TestEndCondition:
    """Test cases for the EndCondition model."""

    def test_create_end_condition_date(self):
        """Test creating a date-based end condition."""
        end_date = datetime(2024, 12, 31)
        condition = EndCondition(
            type=EndConditionType.DATE,
            value=end_date
        )
        assert condition.type == EndConditionType.DATE
        assert condition.value == end_date

    def test_create_end_condition_count(self):
        """Test creating a count-based end condition."""
        condition = EndCondition(
            type=EndConditionType.COUNT,
            value=5
        )
        assert condition.type == EndConditionType.COUNT
        assert condition.value == 5

    def test_end_condition_validation_invalid_type(self):
        """Test that creating an end condition with invalid type raises ValueError."""
        with pytest.raises(ValueError, match="Invalid end condition type"):
            EndCondition(
                type="invalid",
                value=datetime(2024, 12, 31)
            )

    def test_end_condition_validation_invalid_date_value(self):
        """Test that creating a date-type end condition with non-datetime value raises ValueError."""
        with pytest.raises(ValueError, match="End condition value must be datetime for Date type"):
            EndCondition(
                type=EndConditionType.DATE,
                value="not a datetime"
            )

    def test_end_condition_validation_invalid_count_value(self):
        """Test that creating a count-type end condition with non-integer value raises ValueError."""
        with pytest.raises(ValueError, match="End condition value must be positive integer for Count type"):
            EndCondition(
                type=EndConditionType.COUNT,
                value="not an integer"
            )

    def test_end_condition_validation_negative_count_value(self):
        """Test that creating a count-type end condition with negative value raises ValueError."""
        with pytest.raises(ValueError, match="End condition value must be positive integer for Count type"):
            EndCondition(
                type=EndConditionType.COUNT,
                value=-5
            )

    def test_end_condition_validation_zero_count_value(self):
        """Test that creating a count-type end condition with zero value raises ValueError."""
        with pytest.raises(ValueError, match="End condition value must be positive integer for Count type"):
            EndCondition(
                type=EndConditionType.COUNT,
                value=0
            )