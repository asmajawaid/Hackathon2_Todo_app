# Phase I Todo Console App

A simple console-based todo application implemented in Python.

## Features

- Add tasks with title and optional description
- View all tasks with status indicators
- Update task details
- Delete tasks with confirmation
- Mark tasks as complete/incomplete

## Requirements

- Python 3.12+
- pytest (for testing)

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the application:
```bash
python main.py
```

## Project Structure

- `main.py` - Application entry point
- `src/` - Source code
  - `models.py` - Task data model
  - `services.py` - Business logic
  - `cli.py` - Command-line interface
- `tests/` - Test files