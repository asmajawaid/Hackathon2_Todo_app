import pytest
from datetime import datetime
from src.models import Task, TaskList


class TestTask:
    """Tests for the Task dataclass and its validation"""

    def test_task_creation_valid_parameters(self):
        """Test creating a Task with valid parameters"""
        task = Task(id=1, title="Test task", description="Test description")
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert task.is_complete is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_missing_optional_description(self):
        """Test creating a Task with missing optional description"""
        task = Task(id=1, title="Test task")
        assert task.id == 1
        assert task.title == "Test task"
        assert task.description is None
        assert task.is_complete is False
        assert isinstance(task.created_at, datetime)

    def test_task_creation_empty_title_validation(self):
        """Test Task creation with empty title should fail validation"""
        with pytest.raises(ValueError, match="Title cannot be empty or contain only whitespace"):
            Task(id=1, title="")

    def test_task_creation_whitespace_only_title_validation(self):
        """Test Task creation with whitespace-only title should fail validation"""
        with pytest.raises(ValueError, match="Title cannot be empty or contain only whitespace"):
            Task(id=1, title="   ")

    def test_task_creation_long_title_validation(self):
        """Test Task creation with title exceeding 255 characters should fail validation"""
        long_title = "x" * 256
        with pytest.raises(ValueError, match="Title exceeds 255 character limit"):
            Task(id=1, title=long_title)

    def test_task_creation_long_description_validation(self):
        """Test Task creation with description exceeding 1000 characters should fail validation"""
        long_description = "x" * 1001
        with pytest.raises(ValueError, match="Description exceeds 1000 character limit"):
            Task(id=1, title="Test task", description=long_description)

    def test_task_timestamp_auto_assignment(self):
        """Test Task timestamp is auto-assigned on creation"""
        before_creation = datetime.now()
        task = Task(id=1, title="Test task")
        after_creation = datetime.now()

        assert task.created_at >= before_creation
        assert task.created_at <= after_creation


class TestTaskList:
    """Tests for the TaskList class"""

    def test_tasklist_initialization(self):
        """Test TaskList initialization"""
        task_list = TaskList()
        assert task_list.tasks == []
        assert task_list.size == 0
        assert task_list._next_id == 1

    def test_tasklist_size_property(self):
        """Test TaskList size property"""
        task_list = TaskList()
        assert task_list.size == 0

        task_list.tasks.append(Task(id=1, title="Test task"))
        assert task_list.size == 1

    def test_tasklist_get_next_id(self):
        """Test TaskList get_next_id method"""
        task_list = TaskList()

        assert task_list.get_next_id() == 1
        assert task_list.get_next_id() == 2
        assert task_list.get_next_id() == 3