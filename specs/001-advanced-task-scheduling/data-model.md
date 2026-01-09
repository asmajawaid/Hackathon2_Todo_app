# Data Model: Advanced Task Scheduling

## Overview
Data model extensions for implementing recurring tasks and time-based reminders in the Todo Console Application.

## Task Model Extensions

### Core Task Entity
```
Task:
- id: int (unique identifier)
- title: str (task title/description)
- description: str (optional detailed description)
- completed: bool (completion status)
- priority: str (High/Medium/Low)
- tags: list[str] (optional tags for categorization)
- created_date: datetime (when task was created)
- due_date: datetime (optional due date with time)
- reminder_settings: ReminderSettings (optional reminder configuration)
- is_recurring: bool (flag to indicate if task is recurring)
- recurrence_pattern: RecurrencePattern (optional recurrence configuration)
```

### Recurrence Pattern Entity
```
RecurrencePattern:
- type: str (Daily/Weekly/Monthly)
- interval: int (every N days/weeks/months)
- end_condition: EndCondition (optional end condition)
- next_occurrence: datetime (next occurrence date)
```

### End Condition Entity
```
EndCondition:
- type: str (Date/Count)
- value: datetime or int (end date or occurrence count)
```

### Reminder Settings Entity
```
ReminderSettings:
- reminder_times: list[str] (AtDueTime/10MinutesBefore/1HourBefore/1DayBefore)
- triggered: bool (has reminder been triggered)
```

## State Transitions

### Task State Transitions
- **Active** → **Completed**: When user marks task as complete
- **Completed** → **Active**: When user unmarks completed task
- **Completed** (if recurring) → **New Instance Created**: When recurring task is marked complete

### Recurrence State Transitions
- **Scheduled** → **Due Soon**: When reminder time approaches
- **Due Soon** → **Due Now**: When due time is reached
- **Due Now** → **Overdue**: When due time passes without completion
- **Reminder Triggered**: When reminder notification is shown (one-time)

## Validation Rules

### Task Validation
- Title must not be empty
- Due date (if specified) must be a valid future date
- Priority must be one of: High, Medium, Low

### Recurrence Validation
- Interval must be a positive integer
- Recurrence type must be one of: Daily, Weekly, Monthly
- End condition value must be valid if specified

### Reminder Validation
- Reminder times must be from the allowed set: AtDueTime, 10MinutesBefore, 1HourBefore, 1DayBefore
- Reminder times must not conflict with due date

## Relationships

### Task to Recurrence
- One Task may have zero or one RecurrencePattern (one-to-zero-or-one)
- When Task is recurring, RecurrencePattern defines the recurrence behavior

### Task to Reminders
- One Task may have zero or one ReminderSettings (one-to-zero-or-one)
- When Task has due date, ReminderSettings defines the notification behavior