"""Unit tests for datetime utilities in the Todo Console Application."""

import pytest
from datetime import datetime, timedelta
from src.lib.datetime_utils import calculate_next_occurrence, check_end_condition, get_next_reminder_time, is_reminder_due


class TestCalculateNextOccurrence:
    """Test cases for the calculate_next_occurrence function."""

    def test_calculate_next_occurrence_daily(self):
        """Test calculating next occurrence for daily recurrence."""
        current_date = datetime(2024, 1, 15, 10, 0)
        next_date = calculate_next_occurrence(current_date, 'daily', 1)
        expected = datetime(2024, 1, 16, 10, 0)
        assert next_date == expected

    def test_calculate_next_occurrence_daily_interval(self):
        """Test calculating next occurrence for daily recurrence with interval > 1."""
        current_date = datetime(2024, 1, 15, 10, 0)
        next_date = calculate_next_occurrence(current_date, 'daily', 3)
        expected = datetime(2024, 1, 18, 10, 0)
        assert next_date == expected

    def test_calculate_next_occurrence_weekly(self):
        """Test calculating next occurrence for weekly recurrence."""
        current_date = datetime(2024, 1, 15, 10, 0)  # Monday
        next_date = calculate_next_occurrence(current_date, 'weekly', 1)
        expected = datetime(2024, 1, 22, 10, 0)  # Next Monday
        assert next_date == expected

    def test_calculate_next_occurrence_weekly_interval(self):
        """Test calculating next occurrence for weekly recurrence with interval > 1."""
        current_date = datetime(2024, 1, 15, 10, 0)  # Monday
        next_date = calculate_next_occurrence(current_date, 'weekly', 2)
        expected = datetime(2024, 1, 29, 10, 0)  # Monday in 2 weeks
        assert next_date == expected

    def test_calculate_next_occurrence_monthly(self):
        """Test calculating next occurrence for monthly recurrence."""
        current_date = datetime(2024, 1, 15, 10, 0)
        next_date = calculate_next_occurrence(current_date, 'monthly', 1)
        expected = datetime(2024, 2, 15, 10, 0)
        assert next_date == expected

    def test_calculate_next_occurrence_monthly_interval(self):
        """Test calculating next occurrence for monthly recurrence with interval > 1."""
        current_date = datetime(2024, 1, 15, 10, 0)
        next_date = calculate_next_occurrence(current_date, 'monthly', 3)
        expected = datetime(2024, 4, 15, 10, 0)
        assert next_date == expected

    def test_calculate_next_occurrence_monthly_year_overflow(self):
        """Test calculating next occurrence for monthly recurrence that crosses year boundary."""
        current_date = datetime(2024, 11, 15, 10, 0)
        next_date = calculate_next_occurrence(current_date, 'monthly', 3)
        expected = datetime(2025, 2, 15, 10, 0)
        assert next_date == expected

    def test_calculate_next_occurrence_monthly_end_of_month(self):
        """Test calculating next occurrence for monthly recurrence handling month boundaries."""
        current_date = datetime(2024, 1, 31, 10, 0)  # January has 31 days
        next_date = calculate_next_occurrence(current_date, 'monthly', 1)
        # February doesn't have 31 days, so it should be the last day of February
        expected = datetime(2024, 2, 29, 10, 0)  # 2024 is a leap year
        assert next_date == expected

    def test_calculate_next_occurrence_invalid_type(self):
        """Test that invalid recurrence type raises ValueError."""
        current_date = datetime(2024, 1, 15, 10, 0)
        with pytest.raises(ValueError, match="Invalid recurrence type"):
            calculate_next_occurrence(current_date, 'invalid', 1)

    def test_calculate_next_occurrence_monthly_with_day_of_month(self):
        """Test calculating next occurrence for monthly recurrence with specific day of month."""
        current_date = datetime(2024, 1, 15, 10, 0)
        next_date = calculate_next_occurrence(current_date, 'monthly', 1, day_of_month=20)
        expected = datetime(2024, 2, 20, 10, 0)
        assert next_date == expected


class TestCheckEndCondition:
    """Test cases for the check_end_condition function."""

    def test_check_end_condition_no_condition(self):
        """Test that no end condition returns False."""
        pattern = {'end_condition': {}}
        result = check_end_condition(pattern, 1, datetime.now())
        assert result is False

    def test_check_end_condition_count_not_met(self):
        """Test that count end condition returns False when count not reached."""
        pattern = {
            'end_condition': {
                'type': 'Count',
                'value': 5
            }
        }
        result = check_end_condition(pattern, 3, datetime.now())
        assert result is False

    def test_check_end_condition_count_met(self):
        """Test that count end condition returns True when count is reached."""
        pattern = {
            'end_condition': {
                'type': 'Count',
                'value': 5
            }
        }
        result = check_end_condition(pattern, 5, datetime.now())
        assert result is True

    def test_check_end_condition_count_exceeded(self):
        """Test that count end condition returns True when count is exceeded."""
        pattern = {
            'end_condition': {
                'type': 'Count',
                'value': 5
            }
        }
        result = check_end_condition(pattern, 10, datetime.now())
        assert result is True

    def test_check_end_condition_date_not_met(self):
        """Test that date end condition returns False when date not reached."""
        future_date = datetime(2025, 12, 31)
        pattern = {
            'end_condition': {
                'type': 'Date',
                'value': future_date
            }
        }
        current_date = datetime(2024, 1, 1)
        result = check_end_condition(pattern, 1, current_date)
        assert result is False

    def test_check_end_condition_date_met(self):
        """Test that date end condition returns True when date is reached."""
        past_date = datetime(2023, 1, 1)
        pattern = {
            'end_condition': {
                'type': 'Date',
                'value': past_date
            }
        }
        current_date = datetime(2024, 1, 1)
        result = check_end_condition(pattern, 1, current_date)
        assert result is True

    def test_check_end_condition_date_same_day(self):
        """Test that date end condition returns True when current date equals end date."""
        same_date = datetime(2024, 5, 15)
        pattern = {
            'end_condition': {
                'type': 'Date',
                'value': same_date
            }
        }
        result = check_end_condition(pattern, 1, same_date)
        assert result is True

    def test_check_end_condition_invalid_type(self):
        """Test that invalid end condition type returns False."""
        pattern = {
            'end_condition': {
                'type': 'InvalidType',
                'value': 5
            }
        }
        result = check_end_condition(pattern, 1, datetime.now())
        assert result is False


class TestGetNextReminderTime:
    """Test cases for the get_next_reminder_time function."""

    def test_get_next_reminder_time_at_due_time(self):
        """Test getting reminder time for 'AtDueTime'."""
        due_date = datetime(2024, 5, 15, 10, 0)
        reminder_time = get_next_reminder_time(due_date, 'AtDueTime')
        assert reminder_time == due_date

    def test_get_next_reminder_time_10_minutes_before(self):
        """Test getting reminder time for '10MinutesBefore'."""
        due_date = datetime(2024, 5, 15, 10, 0)
        reminder_time = get_next_reminder_time(due_date, '10MinutesBefore')
        expected = due_date - timedelta(minutes=10)
        assert reminder_time == expected

    def test_get_next_reminder_time_1_hour_before(self):
        """Test getting reminder time for '1HourBefore'."""
        due_date = datetime(2024, 5, 15, 10, 0)
        reminder_time = get_next_reminder_time(due_date, '1HourBefore')
        expected = due_date - timedelta(hours=1)
        assert reminder_time == expected

    def test_get_next_reminder_time_1_day_before(self):
        """Test getting reminder time for '1DayBefore'."""
        due_date = datetime(2024, 5, 15, 10, 0)
        reminder_time = get_next_reminder_time(due_date, '1DayBefore')
        expected = due_date - timedelta(days=1)
        assert reminder_time == expected

    def test_get_next_reminder_time_invalid_type(self):
        """Test that invalid reminder time type raises ValueError."""
        due_date = datetime(2024, 5, 15, 10, 0)
        with pytest.raises(ValueError, match="Invalid reminder time"):
            get_next_reminder_time(due_date, 'InvalidTime')


class TestIsReminderDue:
    """Test cases for the is_reminder_due function."""

    def test_is_reminder_due_no_settings(self):
        """Test that no reminder settings returns False."""
        result = is_reminder_due(None, datetime.now())
        assert result is False

    def test_is_reminder_due_no_due_date(self):
        """Test that no due date returns False."""
        settings = {'reminder_times': ['10MinutesBefore'], 'triggered': False}
        result = is_reminder_due(settings, None)
        assert result is False

    def test_is_reminder_due_already_triggered(self):
        """Test that already triggered reminder returns False."""
        due_date = datetime.now() + timedelta(minutes=5)
        settings = {'reminder_times': ['10MinutesBefore'], 'triggered': True}
        result = is_reminder_due(settings, due_date)
        assert result is False

    def test_is_reminder_due_not_yet_due(self):
        """Test that reminder not yet due returns False."""
        # Set due date to 10 minutes in the future
        due_date = datetime.now() + timedelta(minutes=10)
        # Configure reminder for 5 minutes before
        settings = {'reminder_times': ['5MinutesBefore'], 'triggered': False}
        result = is_reminder_due(settings, due_date)
        # The reminder should trigger at due_date - 5 min = now + 5 min, which is in the future
        assert result is False

    def test_is_reminder_due_at_due_time(self):
        """Test that reminder at due time returns True when due."""
        # Set due date to 5 minutes ago (so it's due now)
        due_date = datetime.now() - timedelta(minutes=5)
        settings = {'reminder_times': ['AtDueTime'], 'triggered': False}
        result = is_reminder_due(settings, due_date)
        assert result is True

    def test_is_reminder_due_before_due_time(self):
        """Test that reminder before due time returns True when due."""
        # Set due date to now
        due_date = datetime.now()
        # Configure reminder for 10 minutes before
        settings = {'reminder_times': ['10MinutesBefore'], 'triggered': False}
        # The reminder should have triggered 10 minutes ago, so it's due now
        result = is_reminder_due(settings, due_date)
        assert result is True