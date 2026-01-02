# Quickstart Guide: Phase I Todo Console App

## Developer Setup

### Prerequisites
- Python 3.12+ (as required by constitution)
- pip package manager
- Git (for version control)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Install dependencies (only pytest for testing)
pip install pytest

# Verify installation
python -c "import pytest; print(pytest.__version__)"
```

### Project Structure
```
todo-console-app/
├── main.py                 # Application entry point
├── src/
│   ├── models.py          # Task data model
│   ├── services.py        # Business logic layer
│   └── cli.py             # Command-line interface
├── tests/
│   ├── test_models.py     # Model tests
│   ├── test_services.py   # Service tests
│   └── test_cli.py        # CLI tests
└── requirements.txt       # Dependencies (empty - only stdlib + pytest)
```

## Running the Application

### Direct execution
```bash
python main.py
```

### Running tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_models.py

# Run with coverage
pytest --cov=src
```

## User Guide

### Starting the Application
1. Execute `python main.py`
2. The main menu will display with 6 options
3. Follow the on-screen prompts

### Main Menu Options
```
TODO CONSOLE APP
================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
Choose an option (1-6):
```

### Feature Workflows

#### Adding a Task
1. Select option 1
2. Enter task title (required)
3. Optionally enter task description
4. Task is added with "Incomplete" status

#### Viewing Tasks
1. Select option 2
2. All tasks are displayed with:
   - ID number
   - Title
   - Description (if exists)
   - Status indicator ([ ] incomplete, [x] complete)
   - Creation timestamp

#### Updating a Task
1. Select option 3
2. Enter task ID to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

#### Deleting a Task
1. Select option 4
2. Enter task ID to delete
3. Confirm deletion (y/n)
4. Task is removed from list

#### Toggling Task Status
1. Select option 5
2. Enter task ID to toggle
3. Status changes from complete ↔ incomplete

## Testing Strategy

### Unit Tests
- Model tests: Validate Task dataclass and validation
- Service tests: Validate business logic and error handling
- CLI tests: Validate user interface and input handling

### Test Coverage Goals
- 100% service layer coverage
- 90% CLI layer coverage
- Parameterized tests for edge cases

### Running Tests
```bash
# Run all tests with verbose output
pytest -v

# Run tests with coverage report
pytest --cov=src --cov-report=html

# Run specific test category
pytest tests/test_services.py -v
```

## Troubleshooting

### Common Issues

#### UTF-8 Encoding Issues
- **Problem**: Special characters not displaying correctly
- **Solution**: Ensure terminal supports UTF-8 encoding
- **Windows**: Use Command Prompt or PowerShell with UTF-8 code page

#### Task ID Mismatch
- **Problem**: "Task not found" errors after deletion
- **Solution**: The application re-displays the current task list after operations that affect IDs

#### Empty Task List
- **Problem**: "No tasks found" when trying to update/delete
- **Solution**: Add tasks first using option 1

### Error Messages
- **"Title cannot be empty"**: Task titles are required
- **"Task with ID X not found"**: Task may have been deleted
- **"Task list is full (max 1000 tasks)"**: Reached maximum capacity
- **"Invalid input"**: User entered unexpected input type

## Development Guidelines

### Code Standards
- Full type hints required for all functions
- Maximum 50 lines per function
- Descriptive variable names
- Follow PEP 8 style guide

### Architecture Principles
- Models: Data structures only (no business logic)
- Services: Business logic only (no UI concerns)
- CLI: User interface only (no business logic)
- Main: Application flow coordination only

### Testing Requirements
- All functions must have corresponding unit tests
- Error paths must be tested
- Edge cases must be covered
- Test input validation thoroughly