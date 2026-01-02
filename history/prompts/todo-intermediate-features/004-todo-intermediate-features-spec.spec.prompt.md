---
id: 004
title: todo-intermediate-features-spec
stage: spec
date: 2026-01-01
surface: agent
model: claude-opus-4-5-20251101
feature: todo-intermediate-features
branch: todo-intermediate-features
user: default_user
command: sp.tasks
labels: ["spec", "todo", "intermediate", "features"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - D:\Q4_SirHamzahSyed\Hackathon_2\specs\todo-intermediate-features\spec.md
  - D:\Q4_SirHamzahSyed\Hackathon_2\specs\todo-intermediate-features\plan.md
  - D:\Q4_SirHamzahSyed\Hackathon_2\specs\todo-intermediate-features\tasks.md
tests:
  - no new tests added in this phase
---

## Prompt

You are an expert Spec-Driven Development architect for the "Evolution of Todo" hackathon project. We have successfully completed Phase 1 Basic Level (5 core features: Add, View, Update, Delete, Mark as Complete) using strict spec-driven process. Now we are moving to the Intermediate Level to make the console app more polished and practical. Intermediate Level Features to add: 1. Due Dates – Allow setting a due date (and optionally time) for tasks 2. Priorities & Tags/Categories – Assign priority levels (High, Medium, Low) and/or custom tags/categories (e.g., work, personal, shopping) 3. Search & Filter – Search tasks by keyword; filter by status (pending/completed), priority, tag, or due date range 4. Sort Tasks – Sort the task list by due date, priority, creation date, or title alphabetically Your task: Generate a complete, professional specification update for these Intermediate Level features. Output as Markdown content that can be appended to or replace the existing speckit.specify (or saved as speckit.specify.intermediate.md). Structure the specification clearly with these sections: # Intermediate Level Features Specification ## Overview Brief summary of the goal: enhance organization and usability of the in-memory console Todo app. ## User Stories Write clear, concise user stories for each feature (one or more per feature). Examples: - As a user, I want to set a due date for a task so that I know when it needs to be completed. - As a user, I want to assign a priority level so that I can focus on important tasks first. - As a user, I want to filter tasks by status and priority so that I can see only what matters right now. ## Data Model Updates Describe required changes to the Task data structure (currently likely: id, title, description, completed). Suggested additions: - due_date: Optional datetime (date + optional time) - priority: String enum ("High", "Medium", "Low", default "Medium") - tags: List of strings (e.g., ["work", "urgent"]) Show before/after example of a task dictionary. ## Functional Requirements Detailed behavior for each feature: 1. Due Dates - Add due date during task creation or update - Format: YYYY-MM-DD or YYYY-MM-DD HH:MM - Display due date in task list (with warning if overdue) - Handle invalid date input gracefully 2. Priorities & Tags/Categories - Set priority during add/update - Add/remove multiple tags - Predefined priority levels only (High/Medium/Low) - Tags are free-form strings 3. Search & Filter - Menu option for search (keyword in title/description) - Filter options: status, priority, tag, due date range, overdue today - Combine multiple filters (AND logic) - Show count of matching tasks 4. Sort Tasks - Default sort: by creation date (newest first) or by due date - Sort options: due date (soonest first), priority (High → Low), title (A-Z), creation date - Apply sort before displaying list ## Acceptance Criteria For each feature, list measurable acceptance criteria. Example: - [ ] When viewing tasks, due date is displayed if set - [ ] Overdue tasks are highlighted (e.g., with "*OVERDUE*" marker) - [ ] User can filter to show only High priority tasks - [ ] Sorting by due date puts soonest due tasks at the top - [ ] Search finds tasks with partial keyword match in title or description ## Console Interface Updates Describe expected changes to menu and display: - New menu options or sub-menus - Enhanced "View Tasks" output with priority, due date, tags - Clear prompts for setting due date, priority, tags ## Constraints Reminder - Still in-memory only (lists/dicts) - No external dependencies - Type hints required - Python 3.12+, Windows compatible - UTF-8 support - No manual coding – implementation must come from refined specs Output only the Markdown content of the Intermediate Level specification. Make it detailed, unambiguous, and ready for the next step: generating speckit.plan updates and tasks. Begin now.

## Response snapshot

# Intermediate Level Features Specification

## Overview

The goal of this specification is to enhance the organization and usability of the in-memory console Todo app by adding intermediate level features. These features will provide users with more sophisticated task management capabilities, including due dates, priority levels, tags, search and filter functionality, and sorting options. The implementation will maintain the existing architecture while extending the data model and adding new functionality to the service layer and CLI interface.

## User Stories

- As a user, I want to set a due date for a task so that I know when it needs to be completed.
- As a user, I want to assign a priority level (High, Medium, Low) to tasks so that I can focus on important tasks first.
- As a user, I want to add custom tags/categories to tasks so that I can organize them by context (work, personal, shopping, etc.).
- As a user, I want to search tasks by keyword so that I can quickly find specific tasks.
- As a user, I want to filter tasks by status, priority, tag, or due date range so that I can see only what matters right now.
- As a user, I want to sort tasks by due date, priority, creation date, or title so that I can organize my view based on my current needs.
- As a user, I want to see overdue tasks highlighted so that I can prioritize urgent tasks.

## Data Model Updates

The Task data structure needs to be extended to support the new features:

**Before:**
```python
class Task:
    id: int
    title: str
    description: Optional[str]
    is_complete: bool
    created_at: datetime
```

**After:**
```python
class Task:
    id: int
    title: str
    description: Optional[str]
    is_complete: bool
    created_at: datetime
    due_date: Optional[datetime]
    priority: str  # "High", "Medium", "Low" (default "Medium")
    tags: List[str]  # List of string tags
```

The TaskList collection remains the same, but will now store tasks with the extended data model.

## Functional Requirements

### 1. Due Dates
- Users can add a due date during task creation or update an existing task to include a due date
- Due date format: YYYY-MM-DD or YYYY-MM-DD HH:MM (24-hour format)
- Tasks with due dates should be displayed with the due date in the task list
- Overdue tasks (due date is in the past) should be visually highlighted
- The system should handle invalid date input gracefully with appropriate error messages
- Tasks without due dates should be displayed without a due date indicator

### 2. Priorities & Tags/Categories
- Users can set priority level during task creation or update (High, Medium, Low only)
- Default priority is "Medium" if not specified
- Users can add multiple tags to a task during creation or update
- Tags are free-form strings with no predefined restrictions
- Users can remove tags from a task
- Priority and tags should be displayed in the task list view
- Validation should ensure only valid priority levels are accepted

### 3. Search & Filter
- Add a search menu option that allows users to search for tasks by keyword in title or description
- Add filter options for status (pending/completed), priority (High/Medium/Low), tags, and due date range
- Include a special filter for overdue tasks and tasks due today
- Users should be able to combine multiple filters using AND logic
- Display the count of matching tasks after applying filters
- Search should support partial keyword matches (substring matching)
- Filter operations should be accessible through the CLI menu system

### 4. Sort Tasks
- Default sort should be by creation date (newest first) or by due date if due dates exist
- Provide sort options: due date (soonest first), priority (High → Low → Medium), title (A-Z), creation date (newest first)
- Sorting should be applied before displaying the task list
- Users should be able to select their preferred sort method through the CLI menu
- Sort selection should persist until changed by the user

## Acceptance Criteria

- [ ] When adding a task, user can optionally specify a due date in YYYY-MM-DD or YYYY-MM-DD HH:MM format
- [ ] When updating a task, user can optionally set or modify the due date
- [ ] When viewing tasks, due date is displayed if set (format: YYYY-MM-DD HH:MM)
- [ ] Overdue tasks are highlighted with "*OVERDUE*" marker in the task list
- [ ] Tasks due today are highlighted with "*DUE TODAY*" marker
- [ ] User can set priority level during task creation (High, Medium, Low only)
- [ ] User can update priority level of existing tasks
- [ ] Priority is displayed in the task list view (H/M/L or full name)
- [ ] User can add multiple tags to a task during creation or update
- [ ] User can view all tags associated with a task in the task list
- [ ] User can search tasks by keyword in title or description
- [ ] Search returns all tasks containing the keyword in title or description (case-insensitive)
- [ ] User can filter tasks by status (pending/completed)
- [ ] User can filter tasks by priority (High, Medium, Low)
- [ ] User can filter tasks by specific tags
- [ ] User can filter tasks by due date range (e.g., this week, this month)
- [ ] User can filter for overdue tasks only
- [ ] User can filter for tasks due today only
- [ ] Multiple filters can be combined using AND logic
- [ ] Task count is displayed showing number of matching tasks after applying filters
- [ ] User can sort tasks by due date (soonest first)
- [ ] User can sort tasks by priority (High → Medium → Low)
- [ ] User can sort tasks by title (A-Z)
- [ ] User can sort tasks by creation date (newest first)
- [ ] Default sort is by creation date (newest first)
- [ ] Sort selection persists until changed by the user
- [ ] All new functionality handles invalid input gracefully with appropriate error messages
- [ ] All new functionality maintains existing behavior for unchanged features
- [ ] All new functionality follows the same return tuple pattern (bool, str, Optional[T])

## Console Interface Updates

### New Menu Options
- Add "Search Tasks" option to the main menu
- Add "Filter Tasks" option to the main menu
- Add "Sort Tasks" option to the main menu
- Update "Add Task" and "Update Task" options to include prompts for due date, priority, and tags

### Enhanced "View Tasks" Output
- Display due date in format "YYYY-MM-DD HH:MM" if set
- Highlight overdue tasks with "*OVERDUE*" prefix
- Highlight tasks due today with "*DUE TODAY*" prefix
- Display priority level (H/M/L or full name)
- Display tags in square brackets separated by commas [tag1, tag2, tag3]
- Show task count at the top of the list

### Updated Prompts
- When adding/updating tasks, prompt for due date (optional, format: YYYY-MM-DD or YYYY-MM-DD HH:MM)
- When adding/updating tasks, prompt for priority (High/Medium/Low, default Medium)
- When adding/updating tasks, prompt for tags (comma-separated list, optional)
- When searching, prompt for search keyword
- When filtering, provide submenu for filter options
- When sorting, provide submenu for sort options

## Constraints Reminder
- Implementation must remain in-memory only (using lists/dicts, no database)
- No external dependencies beyond Python 3.12 standard library
- All functions must use type hints
- Compatible with Python 3.12+ and Windows
- Must maintain UTF-8 support throughout
- No manual coding - implementation must come from refined specifications
- Maintain existing functionality while adding new features
- Follow the same tuple return pattern (bool, str, Optional[T]) for all service functions
- Maintain existing error handling patterns
- All new features must be properly tested with unit and integration tests

This specification provides a detailed roadmap for implementing the intermediate level features while maintaining the existing architecture and functionality of the Todo Console App.

## Outcome

- ✅ Impact: Created comprehensive specification for intermediate level features (Due Dates, Priorities & Tags, Search & Filter, Sort Tasks) for the Todo Console App
- 🧪 Tests: No new tests created in this phase (specification phase)
- 📁 Files: Created spec.md, plan.md, and tasks.md files in specs/todo-intermediate-features/
- 🔁 Next prompts: Implementation of the specified features according to the plan and tasks
- 🧠 Reflection: Successfully structured the specification with all required sections and created supporting plan and tasks files for implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Not applicable for this phase
- Prompt variant (if applicable): Not applicable
- Next experiment (smallest change to try): Begin implementation of the features as specified in the tasks.md file