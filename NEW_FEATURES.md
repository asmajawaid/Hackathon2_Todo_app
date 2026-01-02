# Todo Console App - Intermediate Features

## Overview

The Todo Console App has been enhanced with intermediate-level features to improve organization and usability. The application maintains its in-memory, console-based design while adding powerful new capabilities.

## New Features

### 1. Due Dates
- Set optional due dates and times for tasks
- Format: YYYY-MM-DD or YYYY-MM-DD HH:MM
- Visual indicators for overdue and due-today tasks
- Tasks are marked with "*OVERDUE*" if past due and not completed
- Tasks are marked with "*DUE TODAY*" if due today and not completed

### 2. Priorities & Tags
- Assign priority levels: High, Medium, Low
- Add multiple custom tags to tasks (comma-separated)
- Tasks display priority level and associated tags
- Default priority is "Medium" if not specified

### 3. Search & Filter
- **Search**: Find tasks by keyword in title or description
- **Filter by status**: Show pending or completed tasks
- **Filter by priority**: Show tasks with specific priority levels
- **Filter by tags**: Show tasks with specific tags
- **Filter by date range**: Show tasks within a specific date range
- **Filter for overdue**: Show only overdue tasks
- **Filter for due today**: Show only tasks due today
- **Combined filters**: Apply multiple filters simultaneously

### 4. Sort Tasks
- Sort by due date (soonest first)
- Sort by priority (High → Medium → Low)
- Sort by title (A-Z)
- Sort by creation date (newest first)

## Updated Menu Options

The main menu now includes 9 options:

1. **Add Task** - Create new tasks with due date, priority, and tags
2. **View All Tasks** - Display all tasks with enhanced information
3. **Search Tasks** - Find tasks by keyword
4. **Filter Tasks** - Apply various filters to task list
5. **Sort Tasks** - Sort tasks by different criteria
6. **Update Task** - Modify existing tasks with all new fields
7. **Delete Task** - Remove tasks from the list
8. **Mark Task Complete/Incomplete** - Toggle task status
9. **Exit** - Close the application

## Enhanced Task Display

Tasks now display with additional information:

```
YOUR TASKS (3 total):
--------------------------------------------------------------------------------
 1. [ ] Complete project proposal - URGENT *OVERDUE*
      Description: Write and submit the project proposal
      Due: 2026-01-10 17:00
      Priority: High | Tags: [work, important, urgent]
      Created: 2026-01-01 23:40:28
 2. [ ] Buy groceries
      Description: Milk, bread, eggs, fruits
      Due: 2026-01-05 18:00
      Priority: Medium | Tags: [personal, shopping]
      Created: 2026-01-01 23:40:28
 3. [ ] Call dentist
      Description: Schedule annual checkup
      Due: 2025-12-20 10:00
      Priority: Low | Tags: [personal, health]
      Created: 2026-01-01 23:40:28
--------------------------------------------------------------------------------
```

## Backward Compatibility

All original features remain fully functional:
- Add, View, Update, Delete tasks
- Mark tasks as complete/incomplete
- All existing functionality preserved
- All existing tests continue to pass

## Technical Implementation

- Maintains in-memory storage (no database)
- Preserves existing architecture
- Full type hint coverage
- All new functionality includes comprehensive tests
- Clean separation of concerns maintained

## Usage Examples

### Adding a Task with New Features
When adding a task, you'll be prompted for:
- Title (required)
- Description (optional)
- Due date (optional, format: YYYY-MM-DD or YYYY-MM-DD HH:MM)
- Priority (High/Medium/Low, default: Medium)
- Tags (comma-separated, optional)

### Filtering Tasks
Choose "Filter Tasks" and select from options:
- Filter by status (pending/completed)
- Filter by priority (High/Medium/Low)
- Filter by specific tag
- Filter by due date range
- Show only overdue tasks
- Show only tasks due today
- Apply multiple filters together

### Sorting Tasks
Choose "Sort Tasks" and select:
- Sort by due date
- Sort by priority
- Sort by title
- Sort by creation date

Each sort option allows ascending or descending order.