# Implementation Tasks: Todo Backend JWT Authentication (Updated)

**Feature**: Todo Backend JWT Authentication (Updated)
**Branch**: 003-todo-backend-jwt-updated
**Created**: 2026-01-12
**Input**: specs/003-todo-backend-jwt-updated/spec.md

## Overview

Implementation of a FastAPI backend for the Todo application with JWT authentication. The backend will provide REST API endpoints for all Basic Level Todo features (Add Task, View Task List, Update Task, Mark as Complete, Delete Task) with user data isolation. Authentication is handled via JWT tokens issued by Better Auth, with verification performed server-side. Data is persisted using SQLModel ORM with Neon Serverless PostgreSQL.

## Implementation Strategy

**MVP First**: Implement User Story 1 (Add Task) as a minimal viable product with basic JWT authentication, database models, and one endpoint. Then incrementally add other user stories.

**Incremental Delivery**: Each user story builds on the previous, creating a working system that gradually gains functionality.

## Phase 1: Setup (Project Initialization)

Initialize the project structure and install dependencies.

- [X] T001 Create project directory structure: backend/app/, backend/tests/, backend/requirements.txt, backend/alembic/
- [X] T002 [P] Initialize requirements.txt with FastAPI, SQLModel, python-jose, asyncpg, uvicorn, pytest
- [X] T003 Create backend/app/__init__.py
- [X] T004 Create backend/app/main.py with basic FastAPI app
- [X] T005 Create backend/tests/__init__.py

## Phase 2: Foundational (Blocking Prerequisites)

Core infrastructure that all user stories depend on.

- [X] T006 Create backend/app/config.py for application settings
- [X] T007 Create backend/app/database/connection.py for database connection setup
- [X] T008 Create backend/app/database/models.py with Task SQLModel
- [X] T009 Create backend/app/schemas/__init__.py
- [X] T010 Create backend/app/schemas/task.py with Pydantic models
- [X] T011 Create backend/app/utils/jwt_utils.py with JWT verification functions
- [X] T012 Create backend/app/middleware/auth_middleware.py with JWT authentication middleware
- [X] T013 Create backend/app/api/deps.py with dependency injection functions
- [X] T014 Create backend/app/constants.py with application constants

## Phase 3: User Story 1 - Add Task (Priority: P1)

As an authenticated user, I want to create new tasks so that I can track my personal to-do items.

**Goal**: Enable authenticated users to create new tasks with proper validation and persistence.

**Independent Test**: Can be fully tested by authenticating with a JWT token and sending a POST request to create a task, then verifying the task is stored and retrievable.

**Acceptance**:
- Given I am an authenticated user with a valid JWT, When I submit a task with a title, Then the task is created with a unique ID and returned to me
- Given I am an authenticated user with a valid JWT, When I submit a task with invalid data, Then I receive an appropriate error message

- [X] T015 [P] [US1] Create backend/app/services/__init__.py
- [X] T016 [P] [US1] Create backend/app/services/task_service.py with create_task function
- [X] T017 [P] [US1] Create backend/app/api/routes/__init__.py
- [X] T018 [P] [US1] Create backend/app/api/routes/tasks.py with POST /api/tasks endpoint
- [X] T019 [P] [US1] Integrate JWT authentication dependency with the create task endpoint
- [X] T020 [US1] Test: Create test for successful task creation in backend/tests/test_api/test_tasks.py
- [X] T021 [US1] Test: Create test for invalid data handling in backend/tests/test_api/test_tasks.py

## Phase 4: User Story 2 - View Task List (Priority: P1)

As an authenticated user, I want to view all my tasks so that I can see what I need to do.

**Goal**: Enable authenticated users to retrieve all their tasks with proper user isolation.

**Independent Test**: Can be fully tested by authenticating with a JWT token and retrieving tasks via GET request to see all tasks for the authenticated user.

**Acceptance**:
- Given I am an authenticated user with existing tasks, When I request my task list, Then I see only my tasks and not others' tasks
- Given I am an authenticated user with no tasks, When I request my task list, Then I receive an empty list

- [X] T022 [P] [US2] Extend backend/app/services/task_service.py with get_user_tasks function
- [X] T023 [P] [US2] Add GET /api/tasks endpoint to backend/app/api/routes/tasks.py
- [X] T024 [US2] Test: Create test for retrieving user's tasks in backend/tests/test_api/test_tasks.py
- [X] T025 [US2] Test: Create test for empty task list in backend/tests/test_api/test_tasks.py
- [X] T026 [US2] Test: Create test for user data isolation (can't access other users' tasks) in backend/tests/test_api/test_tasks.py

## Phase 5: User Story 3 - Update Task (Priority: P2)

As an authenticated user, I want to update my tasks (edit details) so that I can keep my todo list current.

**Goal**: Enable authenticated users to update their existing tasks with proper validation and user isolation.

**Independent Test**: Can be fully tested by authenticating with a JWT token and modifying existing tasks, then verifying the changes persist correctly.

**Acceptance**:
- Given I am an authenticated user with a task, When I update its title or description, Then the task details are updated in the system

- [X] T027 [P] [US3] Extend backend/app/services/task_service.py with update_task function
- [X] T028 [P] [US3] Add PUT /api/tasks/{id} endpoint to backend/app/api/routes/tasks.py
- [X] T029 [US3] Test: Create test for successful task update in backend/tests/test_api/test_tasks.py
- [X] T030 [US3] Test: Create test for unauthorized task update (other user's task) in backend/tests/test_api/test_tasks.py

## Phase 6: User Story 4 - Mark as Complete (Priority: P2)

As an authenticated user, I want to mark my tasks as complete/incomplete so that I can track my progress.

**Goal**: Enable authenticated users to toggle the completion status of their tasks.

**Independent Test**: Can be fully tested by authenticating with a JWT token and toggling the completion status of a task, then verifying the status change persists.

**Acceptance**:
- Given I am an authenticated user with a task, When I mark it as complete, Then the task status is updated in the system
- Given I am an authenticated user with a completed task, When I mark it as incomplete, Then the task status is updated in the system

- [X] T031 [P] [US4] Extend backend/app/services/task_service.py with toggle_task_completion function
- [X] T032 [P] [US4] Add PATCH /api/tasks/{id}/complete endpoint to backend/app/api/routes/tasks.py
- [X] T033 [US4] Test: Create test for marking task as complete in backend/tests/test_api/test_tasks.py
- [X] T034 [US4] Test: Create test for marking task as incomplete in backend/tests/test_api/test_tasks.py

## Phase 7: User Story 5 - Delete Task (Priority: P3)

As an authenticated user, I want to delete tasks I no longer need so that I can keep my todo list clean.

**Goal**: Enable authenticated users to delete their own tasks with proper user isolation.

**Independent Test**: Can be fully tested by authenticating with a JWT token and deleting a task, then verifying it no longer appears in the user's task list.

**Acceptance**:
- Given I am an authenticated user with a task, When I delete it, Then the task is removed from my task list

- [X] T035 [P] [US5] Extend backend/app/services/task_service.py with delete_task function
- [X] T036 [P] [US5] Add DELETE /api/tasks/{id} endpoint to backend/app/api/routes/tasks.py
- [X] T037 [US5] Test: Create test for successful task deletion in backend/tests/test_api/test_tasks.py
- [X] T038 [US5] Test: Create test for unauthorized task deletion (other user's task) in backend/tests/test_api/test_tasks.py

## Phase 8: Polish & Cross-Cutting Concerns

Final touches, error handling, and additional functionality.

- [X] T039 Create backend/app/schemas/auth.py with authentication-related Pydantic models
- [X] T040 Create backend/app/services/auth_service.py with authentication business logic
- [X] T041 Create backend/app/utils/exceptions.py with custom exception handlers
- [X] T042 Add proper error handling to all endpoints with standardized error responses
- [X] T043 Create backend/alembic/env.py and backend/alembic.ini for database migrations
- [X] T044 Create backend/alembic/script.py.mako and initial migration in backend/alembic/versions/
- [X] T045 Create backend/tests/test_services/test_task_service.py with service layer tests
- [X] T046 Add comprehensive logging to all service functions
- [X] T047 Add input validation to all request schemas
- [X] T048 Create Dockerfile for containerization
- [X] T049 Create docker-compose.yml for development environment

## Dependencies

- **User Story 2** depends on: User Story 1 (shared infrastructure: authentication, models, database)
- **User Story 3** depends on: User Story 1 (shared infrastructure: authentication, models, database)
- **User Story 4** depends on: User Story 1 (shared infrastructure: authentication, models, database)
- **User Story 5** depends on: User Story 1 (shared infrastructure: authentication, models, database)

## Parallel Execution Examples

Within each user story, these tasks can be executed in parallel:
- **User Story 1**: T015, T016, T017, T018, T019 can run in parallel (different files)
- **User Story 2**: T022, T023 can run in parallel (service and route updates)
- **User Story 3**: T027, T028 can run in parallel (service and route updates)

## Test Coverage

- Unit tests for service layer functions
- API tests for all endpoints with authentication
- Integration tests for user isolation
- Error handling tests for all edge cases