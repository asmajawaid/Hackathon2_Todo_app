"""Models for recurring tasks and scheduling features in the Todo Console Application."""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List, Union
from enum import Enum


class RecurrenceType(Enum):
    """Enumeration for recurrence types."""
    DAILY = "daily"
    WEEKLY = "weekly"
    MONTHLY = "monthly"


class EndConditionType(Enum):
    """Enumeration for end condition types."""
    DATE = "Date"
    COUNT = "Count"


@dataclass
class EndCondition:
    """Represents the end condition for a recurring task."""
    type: EndConditionType
    value: Union[datetime, int]  # Either a date or occurrence count

    def __post_init__(self):
        """Validate end condition after initialization."""
        if not isinstance(self.type, EndConditionType):
            if isinstance(self.type, str):
                try:
                    self.type = EndConditionType(self.type)
                except ValueError:
                    raise ValueError(f"Invalid end condition type: {self.type}. Must be 'Date' or 'Count'")

        if self.type == EndConditionType.DATE:
            if not isinstance(self.value, datetime):
                raise ValueError(f"End condition value must be datetime for Date type, got: {type(self.value)}")
        elif self.type == EndConditionType.COUNT:
            if not isinstance(self.value, int) or self.value <= 0:
                raise ValueError(f"End condition value must be positive integer for Count type, got: {self.value}")


@dataclass
class RecurrencePattern:
    """Represents the recurrence pattern for a recurring task."""
    type: RecurrenceType
    interval: int  # Every N days/weeks/months
    end_condition: Optional[EndCondition] = None
    next_occurrence: Optional[datetime] = None

    def __post_init__(self):
        """Validate recurrence pattern after initialization."""
        if not isinstance(self.type, RecurrenceType):
            if isinstance(self.type, str):
                try:
                    self.type = RecurrenceType(self.type.lower())
                except ValueError:
                    raise ValueError(f"Invalid recurrence type: {self.type}. Must be 'daily', 'weekly', or 'monthly'")

        if not isinstance(self.interval, int) or self.interval <= 0:
            raise ValueError(f"Interval must be a positive integer, got: {self.interval}")

        if self.end_condition is not None and not isinstance(self.end_condition, EndCondition):
            raise ValueError(f"End condition must be an EndCondition instance, got: {type(self.end_condition)}")


@dataclass
class RecurringTask:
    """Represents a recurring task with extended scheduling properties."""
    # Basic task properties
    id: int
    title: str
    description: Optional[str] = None
    is_complete: bool = False
    created_at: datetime = None

    # Scheduling properties
    due_date: Optional[datetime] = None
    priority: str = "Medium"
    tags: List[str] = None
    recurrence_pattern: Optional[RecurrencePattern] = None

    # Reminder properties
    reminder_settings: Optional[dict] = None  # Contains reminder_times and triggered status

    def __post_init__(self):
        """Validate recurring task fields after initialization."""
        # Set created_at if not provided
        if self.created_at is None:
            self.created_at = datetime.now()

        # Set tags to empty list if not provided
        if self.tags is None:
            self.tags = []

        # Validate priority if provided
        if self.priority not in ["High", "Medium", "Low"]:
            raise ValueError("Priority must be one of: High, Medium, Low")

        # Validate recurrence pattern if provided
        if self.recurrence_pattern is not None and not isinstance(self.recurrence_pattern, RecurrencePattern):
            raise ValueError(f"Recurrence pattern must be a RecurrencePattern instance, got: {type(self.recurrence_pattern)}")

        # Set default values for scheduling properties if not provided
        if self.reminder_settings is None:
            self.reminder_settings = {}

        # Validate title
        if not self.title or self.title.strip() == "":
            raise ValueError("Title cannot be empty or contain only whitespace")

        if len(self.title) > 255:
            raise ValueError("Title exceeds 255 character limit")

        # Validate description if provided
        if self.description and len(self.description) > 1000:
            raise ValueError("Description exceeds 1000 character limit")