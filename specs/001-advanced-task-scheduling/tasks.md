---
description: "Task list for Advanced Task Scheduling feature implementation"
---

# Tasks: Advanced Task Scheduling

**Input**: Design documents from `/specs/001-advanced-task-scheduling/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as requested in the feature specification for TDD approach.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/models/, src/services/, src/cli/, src/lib/, tests/unit/
- [X] T002 Initialize Python 3.12+ project with pytest dependencies
- [X] T003 [P] Configure linting and formatting tools

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Extend existing Task model with scheduling properties in src/models/task.py
- [X] T005 [P] Create datetime utilities for scheduling calculations in src/lib/datetime_utils.py
- [X] T006 [P] Update existing TaskService to handle scheduling extensions in src/services/task_service.py
- [X] T007 Create base models for scheduling in src/models/
- [X] T008 Configure error handling for scheduling features

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create Recurring Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create tasks that repeat on a schedule (daily/weekly/monthly) with configurable intervals and end conditions

**Independent Test**: Users can create a recurring task with specified recurrence type (daily/weekly/monthly), interval, and optional end conditions, and the system properly creates the next instance when the task is completed.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T009 [P] [US1] Unit test for RecurringTask model in tests/unit/test_recurring_task.py
- [X] T010 [P] [US1] Unit test for recurrence calculation logic in tests/unit/test_datetime_utils.py

### Implementation for User Story 1

- [X] T011 [P] [US1] Create RecurringTask model in src/models/recurring_task.py
- [X] T012 [P] [US1] Create RecurrencePattern model in src/models/recurring_task.py
- [X] T013 [P] [US1] Create EndCondition model in src/models/recurring_task.py
- [X] T014 [US1] Implement recurrence calculation functions in src/lib/datetime_utils.py
- [X] T015 [US1] Extend TaskService with recurring task functionality in src/services/task_service.py
- [X] T016 [US1] Update CLI menu to include recurring task creation in src/cli/menu.py
- [X] T017 [US1] Implement recurring task creation logic in src/cli/menu.py
- [X] T018 [US1] Add validation for recurrence properties in src/models/recurring_task.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Set Due Date & Time with Reminders (Priority: P1)

**Goal**: Allow users to set specific due dates and times for tasks and receive console-based reminder notifications

**Independent Test**: Users can set a due date and time for a task, select reminder preferences, and receive console notifications at specified times before the due date.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [X] T019 [P] [US2] Unit test for ReminderSettings model in tests/unit/test_task.py
- [X] T020 [P] [US2] Unit test for reminder service logic in tests/unit/test_reminder_service.py

### Implementation for User Story 2

- [X] T021 [P] [US2] Create ReminderSettings model in src/models/task.py
- [X] T022 [P] [US2] Create ReminderService in src/services/reminder_service.py
- [X] T023 [US2] Implement reminder checking logic in src/services/reminder_service.py
- [X] T024 [US2] Implement non-blocking reminder notification system in src/services/reminder_service.py
- [X] T025 [US2] Update Task model with due date and reminder properties in src/models/task.py
- [X] T026 [US2] Update CLI menu to include due date and reminder options in src/cli/menu.py
- [X] T027 [US2] Add console notification display for reminders in src/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Manage Recurring Task Properties (Priority: P2)

**Goal**: Allow users to modify recurrence settings for existing recurring tasks to adjust schedules as needed

**Independent Test**: Users can select a recurring task, modify its recurrence pattern, and the system updates future instances accordingly.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [X] T028 [P] [US3] Unit test for recurring task update functionality in tests/unit/test_task_service.py

### Implementation for User Story 3

- [X] T029 [P] [US3] Implement recurring task update logic in src/services/task_service.py
- [X] T030 [US3] Update CLI menu with recurring task modification options in src/cli/menu.py
- [X] T031 [US3] Add validation for updated recurrence settings in src/models/recurring_task.py
- [X] T032 [US3] Implement logic to preserve existing instances while updating future ones in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - View and Filter Scheduling Information (Priority: P3)

**Goal**: Enable users to view and filter tasks based on their scheduling properties to organize work effectively

**Independent Test**: Users can filter tasks by recurrence type, due date ranges, or reminder status, and the system displays matching tasks appropriately.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [X] T033 [P] [US4] Unit test for scheduling-based filtering in tests/unit/test_task_service.py

### Implementation for User Story 4

- [X] T034 [P] [US4] Implement scheduling-based filtering functions in src/services/task_service.py
- [X] T035 [US4] Update CLI menu with scheduling filter options in src/cli/menu.py
- [X] T036 [US4] Add visual indicators for scheduling status in task listings in src/cli/menu.py
- [X] T037 [US4] Implement search functionality for scheduling properties in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T038 [P] Documentation updates in README.md and docstrings
- [X] T039 Code cleanup and refactoring across all scheduling features
- [X] T040 Performance optimization for scheduling calculations
- [X] T041 [P] Additional unit tests for edge cases in tests/unit/
- [X] T042 Security hardening for input validation
- [X] T043 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for RecurringTask model in tests/unit/test_recurring_task.py"
Task: "Unit test for recurrence calculation logic in tests/unit/test_datetime_utils.py"

# Launch all models for User Story 1 together:
Task: "Create RecurringTask model in src/models/recurring_task.py"
Task: "Create RecurrencePattern model in src/models/recurring_task.py"
Task: "Create EndCondition model in src/models/recurring_task.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence