# Todo Application - Phase I & II

A comprehensive todo application featuring both a console-based Phase I implementation and a modern web-based Phase II backend with JWT authentication.

## Features

### Phase I - Console Application
- Add tasks with title and optional description
- View all tasks with status indicators
- Update task details
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

### Phase II - Web Backend (FastAPI)
- RESTful API endpoints for all Basic Level features
- JWT-based authentication with Better Auth integration
- User data isolation with secure access controls
- Persistent storage with Neon Serverless PostgreSQL
- Complete CRUD operations for tasks
- Task completion status toggling
- Comprehensive error handling with standardized responses

## Requirements

### Phase I (Console App)
- Python 3.12+
- pytest (for testing)

### Phase II (Web Backend)
- Python 3.12+
- FastAPI
- SQLModel
- python-jose (for JWT handling)
- asyncpg (for PostgreSQL connectivity)
- uvicorn (ASGI server)

## Installation

### Phase I - Console Application
1. Navigate to the phase_1 directory: `cd phase_1`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python main.py`

### Phase II - Backend Service
1. Navigate to the backend directory: `cd backend`
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables (DATABASE_URL, JWT_SECRET, etc.)
4. Run database migrations: `alembic upgrade head`
5. Start the server: `uvicorn app.main:app --reload --port 8000`

## Project Structure

### Phase I (Console App)
- `phase_1/main.py` - Application entry point
- `phase_1/src/` - Source code
  - `models.py` - Task data model
  - `services.py` - Business logic
  - `cli.py` - Command-line interface
- `phase_1/tests/` - Test files

### Phase II (Web Backend)
- `backend/app/` - Main application package
  - `main.py` - FastAPI application entry point
  - `config.py` - Configuration settings
  - `database/` - Database models and connection
    - `models.py` - SQLModel database models
    - `connection.py` - Database connection setup
  - `schemas/` - Pydantic models for request/response validation
  - `api/` - API routers and dependencies
    - `routes/` - API route definitions
  - `services/` - Business logic layer
  - `middleware/` - Authentication and other middleware
  - `utils/` - Utility functions
  - `constants.py` - Application constants
- `backend/tests/` - Test files
  - `test_api/` - API endpoint tests
  - `test_services/` - Service layer tests
- `backend/requirements.txt` - Python dependencies
- `backend/alembic/` - Database migration files
- `backend/Dockerfile` - Containerization configuration
- `backend/docker-compose.yml` - Development environment

## API Endpoints (Phase II)

### Authentication
All endpoints require JWT token in Authorization header as `Bearer {token}`

### Task Management
- `GET /api/tasks` - Get all user's tasks
- `POST /api/tasks` - Create new task
- `GET /api/tasks/{id}` - Get specific task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `PATCH /api/tasks/{id}/complete` - Toggle completion status

## Testing

### Phase I
Run from phase_1 directory: `pytest`

### Phase II
Run from backend directory: `pytest`