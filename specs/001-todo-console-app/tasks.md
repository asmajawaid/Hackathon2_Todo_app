# Implementation Tasks: Phase I Todo Console App

**Feature**: Phase I Todo Console App
**Branch**: 001-todo-console-app
**Generated from**: spec.md, plan.md, data-model.md, service-contracts.md

## Implementation Strategy

This task breakdown follows TDD approach with tests written before implementation. Each user story can be implemented independently after foundational setup is complete.

- **Phase 1**: Project setup and foundational structure
- **Phase 2**: Foundational models and tests (BLOCKS all user stories)
- **Phase 3-7**: User stories in priority order (P1, P2, P3)
- **Phase 8**: Main application entry point
- **Phase 9**: Integration testing
- **Phase 10**: Polish and documentation

**MVP Scope**: Phases 1, 2, 3, 4, 8-minimal (Add and View tasks functionality)

## Dependencies

- Phase 2 BLOCKS all user stories (foundational Task model)
- User stories are independent of each other
- Phase 8 depends on at least US1+US2 for MVP
- Phase 9 depends on Phase 8
- Phase 10 depends on Phase 9

## Parallel Opportunities

- Phase 1: All 7 setup tasks marked [P]
- Phase 2: All 8 test tasks marked [P]
- Each user story: All test tasks marked [P]
- After Phase 2: All 5 user stories can proceed in parallel

---

## Phase 1: Setup (7 tasks)

**Goal**: Initialize project structure and dependencies

- [ ] T001 [P] Create src/ directory structure
- [ ] T002 [P] Create tests/ directory structure
- [ ] T003 [P] Create src/__init__.py file
- [ ] T004 [P] Create main.py file
- [ ] T005 [P] Create requirements.txt with pytest dependency
- [ ] T006 [P] Create .gitignore with Python patterns
- [ ] T007 [P] Initialize project with basic README.md

---

## Phase 2: Foundational (14 tasks)

**Goal**: Create Task model with validation and tests

**Independent Test**: Create Task object with valid parameters and verify all fields are correctly set

- [ ] T008 [P] Write test for Task creation with valid parameters in tests/test_models.py
- [ ] T009 [P] Write test for Task creation with missing optional description in tests/test_models.py
- [ ] T010 [P] Write test for Task creation with empty title validation in tests/test_models.py
- [ ] T011 [P] Write test for Task creation with long title validation in tests/test_models.py
- [ ] T012 [P] Write test for Task creation with long description validation in tests/test_models.py
- [ ] T013 [P] Write test for Task creation with whitespace-only title validation in tests/test_models.py
- [ ] T014 [P] Write test for Task timestamp auto-assignment in tests/test_models.py
- [ ] T015 [P] Write test for TaskList initialization in tests/test_models.py
- [ ] T016 Create Task dataclass in src/models.py with id, title, description, is_complete, created_at
- [ ] T017 Implement Task validation in src/models.py (title length, non-empty, description length)
- [ ] T018 Create TaskList class in src/models.py with tasks list and next_id tracking
- [ ] T019 Implement TaskList methods: size property and get_next_id in src/models.py
- [ ] T020 Add TaskList operations: add_task, get_task_by_id, get_all_tasks in src/models.py
- [ ] T021 Implement TaskList update_task method in src/models.py
- [ ] T022 Implement TaskList delete_task method in src/models.py
- [ ] T023 Implement TaskList toggle_status method in src/models.py

---

## Phase 3: US1 - Add Task P1 (17 tasks)

**Goal**: Implement adding new tasks with title and optional description

**User Story**: As a user, I want to add new tasks to my todo list with a title and optional description so that I can track what I need to do.

**Independent Test**: Add a new task with title and description and verify it appears in the task list

- [ ] T024 [P] [US1] Write test for add_task with valid title and description in tests/test_services.py
- [ ] T025 [P] [US1] Write test for add_task with valid title and no description in tests/test_services.py
- [ ] T026 [P] [US1] Write test for add_task with empty title (should fail) in tests/test_services.py
- [ ] T027 [P] [US1] Write test for add_task with whitespace-only title (should fail) in tests/test_services.py
- [ ] T028 [P] [US1] Write test for add_task with title exceeding 255 characters (should fail) in tests/test_services.py
- [ ] T029 [P] [US1] Write test for add_task with description exceeding 1000 characters (should fail) in tests/test_services.py
- [ ] T030 [P] [US1] Write test for add_task with valid parameters returning correct tuple format in tests/test_services.py
- [ ] T031 [US1] Create add_task function signature in src/services.py
- [ ] T032 [US1] Implement title validation in add_task function in src/services.py
- [ ] T033 [US1] Implement description validation in add_task function in src/services.py
- [ ] T034 [US1] Implement Task object creation in add_task function in src/services.py
- [ ] T035 [US1] Implement adding Task to TaskList in add_task function in src/services.py
- [ ] T036 [US1] Implement success return tuple in add_task function in src/services.py
- [ ] T037 [US1] Implement error return tuple for validation failures in add_task function in src/services.py
- [ ] T038 [US1] Write test for CLI add_task command in tests/test_cli.py
- [ ] T039 [US1] Implement CLI add_task function in src/cli.py
- [ ] T040 [US1] Implement CLI input validation for add_task in src/cli.py

---

## Phase 4: US2 - View Tasks P1 (17 tasks)

**Goal**: Implement viewing all tasks with status indicators

**User Story**: As a user, I want to view all my tasks with status indicators so that I can see what I need to do and what I've completed.

**Independent Test**: View all tasks and verify they display with correct status indicators

- [ ] T041 [P] [US2] Write test for get_all_tasks returning empty list when no tasks in tests/test_services.py
- [ ] T042 [P] [US2] Write test for get_all_tasks returning tasks with correct status in tests/test_services.py
- [ ] T043 [P] [US2] Write test for get_all_tasks returning tasks with titles and descriptions in tests/test_services.py
- [ ] T044 [P] [US2] Write test for get_all_tasks returning correct tuple format in tests/test_services.py
- [ ] T045 [P] [US2] Write test for CLI view all tasks display format in tests/test_cli.py
- [ ] T046 [P] [US2] Write test for CLI view tasks with different status indicators in tests/test_cli.py
- [ ] T047 [US2] Create get_all_tasks function signature in src/services.py
- [ ] T048 [US2] Implement retrieving all tasks from TaskList in get_all_tasks function in src/services.py
- [ ] T049 [US2] Implement success return tuple in get_all_tasks function in src/services.py
- [ ] T050 [US2] Implement error return tuple in get_all_tasks function in src/services.py
- [ ] T051 [US2] Write test for CLI view_tasks function in tests/test_cli.py
- [ ] T052 [US2] Implement CLI view_tasks function in src/cli.py
- [ ] T053 [US2] Implement CLI display format for tasks in src/cli.py
- [ ] T054 [US2] Implement CLI status indicator display in src/cli.py
- [ ] T055 [US2] Implement CLI empty state message in src/cli.py
- [ ] T056 [US2] Implement CLI formatting for multiple tasks in src/cli.py
- [ ] T057 [US2] Add view tasks option to CLI menu in src/cli.py

---

## Phase 5: US3 - Toggle Status P2 (21 tasks)

**Goal**: Implement toggling task completion status

**User Story**: As a user, I want to mark tasks as complete or incomplete so that I can track my progress and know what still needs to be done.

**Independent Test**: Toggle a task's status and verify the change persists

- [ ] T058 [P] [US3] Write test for toggle_task_status with valid task ID (incomplete→complete) in tests/test_services.py
- [ ] T059 [P] [US3] Write test for toggle_task_status with valid task ID (complete→incomplete) in tests/test_services.py
- [ ] T060 [P] [US3] Write test for toggle_task_status with non-existent task ID (should fail) in tests/test_services.py
- [ ] T061 [P] [US3] Write test for toggle_task_status returning correct tuple format in tests/test_services.py
- [ ] T062 [P] [US3] Write test for toggle_task_status with multiple toggles in tests/test_services.py
- [ ] T063 [P] [US3] Write test for CLI toggle status command in tests/test_cli.py
- [ ] T064 [P] [US3] Write test for CLI toggle status with invalid input in tests/test_cli.py
- [ ] T065 [US3] Create toggle_task_status function signature in src/services.py
- [ ] T066 [US3] Implement task lookup by ID in toggle_task_status function in src/services.py
- [ ] T067 [US3] Implement status toggle logic in toggle_task_status function in src/services.py
- [ ] T068 [US3] Implement success return tuple in toggle_task_status function in src/services.py
- [ ] T069 [US3] Implement error return tuple for non-existent task in toggle_task_status function in src/services.py
- [ ] T070 [US3] Implement validation for task ID in toggle_task_status function in src/services.py
- [ ] T071 [US3] Write test for CLI toggle_task_status function in tests/test_cli.py
- [ ] T072 [US3] Implement CLI toggle_task_status function in src/cli.py
- [ ] T073 [US3] Implement CLI input validation for task ID in src/cli.py
- [ ] T074 [US3] Implement CLI success message for toggle in src/cli.py
- [ ] T075 [US3] Implement CLI error message for invalid task ID in src/cli.py
- [ ] T076 [US3] Add toggle status option to CLI menu in src/cli.py
- [ ] T077 [US3] Implement CLI display of updated status after toggle in src/cli.py
- [ ] T078 [US3] Add integration test for add→toggle→view workflow in tests/test_services.py

---

## Phase 6: US4 - Update Task P3 (21 tasks)

**Goal**: Implement updating task details (title/description)

**User Story**: As a user, I want to update task details like title and description so that I can modify my tasks as requirements change.

**Independent Test**: Update a task's title/description and verify the changes persist

- [ ] T079 [P] [US4] Write test for update_task with new title in tests/test_services.py
- [ ] T080 [P] [US4] Write test for update_task with new description in tests/test_services.py
- [ ] T081 [P] [US4] Write test for update_task with both title and description in tests/test_services.py
- [ ] T082 [P] [US4] Write test for update_task with non-existent task ID (should fail) in tests/test_services.py
- [ ] T083 [P] [US4] Write test for update_task with empty title (should fail) in tests/test_services.py
- [ ] T084 [P] [US4] Write test for CLI update task command in tests/test_cli.py
- [ ] T085 [P] [US4] Write test for CLI update task with invalid input in tests/test_cli.py
- [ ] T086 [US4] Create update_task function signature in src/services.py
- [ ] T087 [US4] Implement task lookup by ID in update_task function in src/services.py
- [ ] T088 [US4] Implement title validation in update_task function in src/services.py
- [ ] T089 [US4] Implement description validation in update_task function in src/services.py
- [ ] T090 [US4] Implement title update logic in update_task function in src/services.py
- [ ] T091 [US4] Implement description update logic in update_task function in src/services.py
- [ ] T092 [US4] Implement success return tuple in update_task function in src/services.py
- [ ] T093 [US4] Implement error return tuple for validation failures in update_task function in src/services.py
- [ ] T094 [US4] Implement error return tuple for non-existent task in update_task function in src/services.py
- [ ] T095 [US4] Write test for CLI update_task function in tests/test_cli.py
- [ ] T096 [US4] Implement CLI update_task function in src/cli.py
- [ ] T097 [US4] Implement CLI input validation for update_task in src/cli.py
- [ ] T098 [US4] Implement CLI prompt for new title in src/cli.py
- [ ] T099 [US4] Implement CLI prompt for new description in src/cli.py
- [ ] T100 [US4] Add update task option to CLI menu in src/cli.py

---

## Phase 7: US5 - Delete Task P3 (19 tasks)

**Goal**: Implement deleting tasks with confirmation

**User Story**: As a user, I want to delete tasks with confirmation so that I can remove tasks I no longer need while preventing accidental deletion.

**Independent Test**: Delete a task with confirmation and verify it's removed from the list

- [ ] T101 [P] [US5] Write test for delete_task with valid task ID in tests/test_services.py
- [ ] T102 [P] [US5] Write test for delete_task with non-existent task ID (should fail) in tests/test_services.py
- [ ] T103 [P] [US5] Write test for delete_task returning deleted task object in tests/test_services.py
- [ ] T104 [P] [US5] Write test for CLI delete task command in tests/test_cli.py
- [ ] T105 [P] [US5] Write test for CLI delete task with confirmation 'y' in tests/test_cli.py
- [ ] T106 [P] [US5] Write test for CLI delete task with confirmation 'n' in tests/test_cli.py
- [ ] T107 [US5] Create delete_task function signature in src/services.py
- [ ] T108 [US5] Implement task lookup by ID in delete_task function in src/services.py
- [ ] T109 [US5] Implement task removal from TaskList in delete_task function in src/services.py
- [ ] T110 [US5] Implement success return tuple in delete_task function in src/services.py
- [ ] T111 [US5] Implement error return tuple for non-existent task in delete_task function in src/services.py
- [ ] T112 [US5] Write test for CLI delete_task function in tests/test_cli.py
- [ ] T113 [US5] Implement CLI delete_task function in src/cli.py
- [ ] T114 [US5] Implement CLI confirmation prompt in src/cli.py
- [ ] T115 [US5] Implement CLI input validation for confirmation in src/cli.py
- [ ] T116 [US5] Implement CLI success message for deletion in src/cli.py
- [ ] T117 [US5] Implement CLI error message for invalid task ID in src/cli.py
- [ ] T118 [US5] Add delete task option to CLI menu in src/cli.py
- [ ] T119 [US5] Implement CLI display after deletion in src/cli.py

---

## Phase 8: Main Entry (18 tasks)

**Goal**: Create main application entry point with menu interface

**Independent Test**: Launch application and navigate through menu options

- [ ] T120 [P] Write test for main application startup in tests/test_cli.py
- [ ] T121 [P] Write test for main menu display in tests/test_cli.py
- [ ] T122 [P] Write test for main menu option selection in tests/test_cli.py
- [ ] T123 [P] Write test for main menu exit functionality in tests/test_cli.py
- [ ] T124 [P] Write test for main menu invalid option handling in tests/test_cli.py
- [ ] T125 Create main function in main.py
- [ ] T126 Implement main menu loop in main.py
- [ ] T127 Implement menu option routing in main.py
- [ ] T128 Implement exit functionality in main.py
- [ ] T129 Implement error handling in main.py
- [ ] T130 Import required modules in main.py
- [ ] T131 Implement UTF-8 encoding setup in main.py
- [ ] T132 Create shared TaskList instance in main.py
- [ ] T133 Pass TaskList to service functions in main.py
- [ ] T134 Implement graceful shutdown in main.py
- [ ] T135 Add menu display function in src/cli.py
- [ ] T136 Implement menu option handlers in src/cli.py
- [ ] T137 Implement input validation for menu selection in src/cli.py

---

## Phase 9: Integration Testing (21 tasks)

**Goal**: Validate complete application workflow and error handling

**Independent Test**: Complete end-to-end workflow: add→view→update→toggle→delete tasks

- [ ] T138 [P] Write integration test for complete task lifecycle in tests/test_services.py
- [ ] T139 [P] Write integration test for multiple tasks workflow in tests/test_services.py
- [ ] T140 [P] Write integration test for error handling paths in tests/test_services.py
- [ ] T141 [P] Write integration test for CLI complete workflow in tests/test_cli.py
- [ ] T142 [P] Write integration test for main application flow in tests/test_cli.py
- [ ] T143 [P] Write integration test for boundary conditions (1000 tasks) in tests/test_services.py
- [ ] T144 [P] Write integration test for UTF-8 character handling in tests/test_services.py
- [ ] T145 Write integration test for TaskList size validation in tests/test_models.py
- [ ] T146 Write integration test for TaskList ID management in tests/test_models.py
- [ ] T147 Write integration test for TaskList edge cases in tests/test_models.py
- [ ] T148 Write integration test for service layer error propagation in tests/test_services.py
- [ ] T149 Write integration test for CLI error message display in tests/test_cli.py
- [ ] T150 Write integration test for CLI user input validation in tests/test_cli.py
- [ ] T151 Write integration test for main application error handling in tests/test_cli.py
- [ ] T152 Write performance test for 1000 tasks in tests/test_services.py
- [ ] T153 Write performance test for all operations under 1 second in tests/test_services.py
- [ ] T154 Write test for Task creation timestamp validation in tests/test_models.py
- [ ] T155 Write test for Task validation edge cases in tests/test_models.py
- [ ] T156 Write test for service function return tuple validation in tests/test_services.py
- [ ] T157 Write test for CLI input sanitization in tests/test_cli.py
- [ ] T158 Write test for application state persistence (in-memory) in tests/test_services.py

---

## Phase 10: Polish & Documentation (13 tasks)

**Goal**: Add documentation, type checking, and final polish

**Independent Test**: Run mypy type checking and verify no errors

- [ ] T159 Add type hints to all functions in src/models.py
- [ ] T160 Add type hints to all functions in src/services.py
- [ ] T161 Add type hints to all functions in src/cli.py
- [ ] T162 Add docstrings to all functions in src/models.py
- [ ] T163 Add docstrings to all functions in src/services.py
- [ ] T164 Add docstrings to all functions in src/cli.py
- [ ] T165 Add docstrings to main.py
- [ ] T166 Run mypy type checking on all modules
- [ ] T167 Update README.md with usage instructions
- [ ] T168 Update README.md with feature list
- [ ] T169 Update README.md with installation instructions
- [ ] T170 Add usage examples to README.md
- [ ] T171 Final code review and cleanup