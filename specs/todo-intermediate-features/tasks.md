# Intermediate Level Features - Implementation Tasks

## Phase 1: Setup and Project Structure
- [X] T001 Create specs/todo-intermediate-features directory
- [X] T002 Ensure all prerequisite files exist (models.py, services.py, cli.py)
- [X] T003 Review existing codebase structure for integration points

## Phase 2: Data Model Extensions
- [X] T004 [P] [US1] Extend Task dataclass with due_date field in src/models.py
- [X] T005 [P] [US1] Extend Task dataclass with priority field in src/models.py
- [X] T006 [P] [US1] Extend Task dataclass with tags field in src/models.py
- [X] T007 [P] [US1] Update Task validation to handle new fields in src/models.py
- [X] T008 [P] [US1] Add helper methods for date comparison in src/models.py
- [X] T009 [P] [US1] Add constants for priority levels in src/models.py

## Phase 3: Service Layer Implementation
- [X] T010 [P] [US1] Update add_task function to accept due_date, priority, tags in src/services.py
- [X] T011 [P] [US1] Update update_task function to modify due_date, priority, tags in src/services.py
- [X] T012 [P] [US2] Implement search_tasks function in src/services.py
- [X] T013 [P] [US2] Implement filter_tasks function in src/services.py
- [X] T014 [P] [US3] Implement sort_tasks function in src/services.py
- [X] T015 [P] [US1] Add helper function for date validation in src/services.py
- [X] T016 [P] [US1] Add helper function for priority validation in src/services.py
- [X] T017 [P] [US1] Add helper function for overdue task detection in src/services.py

## Phase 4: CLI Interface Updates
- [X] T018 [P] [US1] Update CLI to prompt for due_date during task creation in src/cli.py
- [X] T019 [P] [US1] Update CLI to prompt for priority during task creation in src/cli.py
- [X] T020 [P] [US1] Update CLI to prompt for tags during task creation in src/cli.py
- [X] T021 [P] [US1] Update CLI to prompt for due_date during task update in src/cli.py
- [X] T022 [P] [US1] Update CLI to prompt for priority during task update in src/cli.py
- [X] T023 [P] [US1] Update CLI to prompt for tags during task update in src/cli.py
- [X] T024 [P] [US2] Add search menu option to CLI in src/cli.py
- [X] T025 [P] [US2] Add filter menu option to CLI in src/cli.py
- [X] T026 [P] [US3] Add sort menu option to CLI in src/cli.py
- [X] T027 [P] [US1] Update task display format to show due_date, priority, tags in src/cli.py
- [X] T028 [P] [US1] Add visual indicators for overdue and due-today tasks in src/cli.py

## Phase 5: Core Features Implementation
### User Story 1: Due Dates and Priorities & Tags
- [X] T029 [US1] Test due date functionality with valid date format
- [X] T030 [US1] Test due date functionality with valid datetime format
- [X] T031 [US1] Test due date functionality with invalid date format
- [X] T032 [US1] Test priority setting with valid levels (High, Medium, Low)
- [X] T033 [US1] Test priority setting with invalid level
- [X] T034 [US1] Test tags functionality with multiple tags
- [X] T035 [US1] Test task display with all new fields

### User Story 2: Search & Filter
- [X] T036 [US2] Implement keyword search in title
- [X] T037 [US2] Implement keyword search in description
- [X] T038 [US2] Implement status filter (pending/completed)
- [X] T039 [US2] Implement priority filter
- [X] T040 [US2] Implement tag filter
- [X] T041 [US2] Implement due date range filter
- [X] T042 [US2] Implement overdue tasks filter
- [X] T043 [US2] Implement due-today tasks filter
- [X] T044 [US2] Implement combined filters (AND logic)

### User Story 3: Sort Tasks
- [X] T045 [US3] Implement sort by due date (soonest first)
- [X] T046 [US3] Implement sort by priority (High → Medium → Low)
- [X] T047 [US3] Implement sort by title (A-Z)
- [X] T048 [US3] Implement sort by creation date (newest first)
- [X] T049 [US3] Implement default sort (by creation date)

## Phase 6: Testing
- [X] T050 [P] [US1] Add unit tests for extended Task model in tests/test_models.py
- [X] T051 [P] [US1] Add unit tests for updated add_task function in tests/test_services.py
- [X] T052 [P] [US1] Add unit tests for updated update_task function in tests/test_services.py
- [X] T053 [P] [US2] Add unit tests for search_tasks function in tests/test_services.py
- [X] T054 [P] [US2] Add unit tests for filter_tasks function in tests/test_services.py
- [X] T055 [P] [US3] Add unit tests for sort_tasks function in tests/test_services.py
- [X] T056 [P] [US1] Add tests for date validation in tests/test_services.py
- [X] T057 [P] [US1] Add tests for priority validation in tests/test_services.py
- [X] T058 [P] [US1] Add tests for overdue task detection in tests/test_services.py
- [X] T059 [P] [US1] Add integration tests for task creation with new fields in tests/test_integration.py
- [X] T060 [P] [US2] Add integration tests for search functionality in tests/test_integration.py
- [X] T061 [P] [US2] Add integration tests for filter functionality in tests/test_integration.py
- [X] T062 [P] [US3] Add integration tests for sort functionality in tests/test_integration.py
- [X] T063 [P] [US1] Add CLI tests for new prompts in tests/test_cli.py
- [X] T064 [P] [US2] Add CLI tests for search menu option in tests/test_cli.py
- [X] T065 [P] [US2] Add CLI tests for filter menu option in tests/test_cli.py
- [X] T066 [P] [US3] Add CLI tests for sort menu option in tests/test_cli.py

## Phase 7: Integration and Polish
- [X] T067 [P] Update main.py to import new functionality
- [X] T068 [P] Update main menu loop to include new options
- [X] T069 [P] Update error handling in main.py for new features
- [X] T070 [P] Add documentation comments for new functions
- [X] T071 [P] Update README with new feature descriptions
- [X] T072 [P] Run all existing tests to ensure no regressions
- [X] T073 [P] Run all new tests to ensure they pass
- [X] T074 [P] Perform end-to-end testing of all new features
- [X] T075 [P] Refactor any duplicated code introduced during implementation

## Dependencies
- T004-T009 must be completed before T010-T017 (Service Layer Implementation depends on Data Model Extensions)
- T010-T017 must be completed before T018-T028 (CLI Interface depends on Service Layer)
- T010-T017 must be completed before T029-T049 (Testing depends on Service Layer)
- T018-T028 must be completed before T064-T066 (CLI Testing depends on CLI Implementation)

## Parallel Execution Examples
- T004, T005, T006 can run in parallel as they modify different aspects of the Task class
- T012, T013, T014 can run in parallel as they implement independent service functions
- T018, T019, T020 can run in parallel as they add different CLI prompts
- T050-T058 can run in parallel as they add independent unit tests

## Implementation Strategy
- MVP: Implement basic due date, priority, and tags functionality (T001-T023, T029-T035)
- Incremental delivery: Add search and filter (T024-T025, T036-T044)
- Complete: Add sorting functionality (T026, T045-T049)
- Polish: Complete testing and integration (T050-T075)