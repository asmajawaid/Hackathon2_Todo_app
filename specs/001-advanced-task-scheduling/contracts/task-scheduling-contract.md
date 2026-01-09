# API Contract: Task Scheduling Features

## Overview
API contract for recurring tasks and reminder functionality in the Todo Console Application.

## Task Creation with Scheduling

### Create Recurring Task
```
POST /tasks
Content-Type: application/json

{
  "title": "string",
  "description": "string",
  "priority": "High|Medium|Low",
  "tags": ["string"],
  "due_date": "datetime",
  "is_recurring": true,
  "recurrence_pattern": {
    "type": "Daily|Weekly|Monthly",
    "interval": "integer",
    "end_condition": {
      "type": "Date|Count",
      "value": "datetime|integer"
    }
  },
  "reminder_settings": {
    "reminder_times": ["AtDueTime|10MinutesBefore|1HourBefore|1DayBefore"]
  }
}
```

**Response**:
```
201 Created
{
  "id": "integer",
  "title": "string",
  "description": "string",
  "completed": false,
  "priority": "High|Medium|Low",
  "tags": ["string"],
  "created_date": "datetime",
  "due_date": "datetime",
  "is_recurring": true,
  "recurrence_pattern": {
    "type": "Daily|Weekly|Monthly",
    "interval": "integer",
    "end_condition": {
      "type": "Date|Count",
      "value": "datetime|integer"
    },
    "next_occurrence": "datetime"
  },
  "reminder_settings": {
    "reminder_times": ["AtDueTime|10MinutesBefore|1HourBefore|1DayBefore"],
    "triggered": false
  }
}
```

## Task Completion with Recurrence

### Complete Recurring Task
```
PUT /tasks/{id}/complete
```

**Behavior**:
- Marks current task as completed
- If task is recurring and end condition not met:
  - Creates new task instance with updated due date
  - Preserves title, description, priority, tags, and recurrence metadata
  - Calculates next occurrence based on recurrence pattern

## Reminder Service

### Check for Due Reminders
```
GET /reminders/due
```

**Response**:
```
{
  "due_reminders": [
    {
      "task_id": "integer",
      "task_title": "string",
      "due_time": "datetime"
    }
  ]
}
```

## Task Management (Extended)

### Update Task with Scheduling
```
PUT /tasks/{id}
Content-Type: application/json

{
  "title": "string",
  "description": "string",
  "priority": "High|Medium|Low",
  "tags": ["string"],
  "due_date": "datetime",
  "is_recurring": "boolean",
  "recurrence_pattern": {
    "type": "Daily|Weekly|Monthly",
    "interval": "integer",
    "end_condition": {
      "type": "Date|Count",
      "value": "datetime|integer"
    }
  },
  "reminder_settings": {
    "reminder_times": ["AtDueTime|10MinutesBefore|1HourBefore|1DayBefore"]
  }
}
```