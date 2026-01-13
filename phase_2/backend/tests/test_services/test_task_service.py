"""Unit Tests for Task Service Layer."""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from uuid import uuid4, UUID
from datetime import datetime
from app.database.models import Task
from app.services.task_service import TaskService


@pytest.mark.asyncio
class TestTaskService:
    """Test class for TaskService methods."""

    async def test_create_task(self):
        """Test successful task creation."""
        title = "Test Task"
        description = "Test Description"
        completed = False
        user_id = "test-user-id"

        # Mock the database session
        mock_session = AsyncMock()
        mock_session.add = MagicMock()
        mock_session.commit = AsyncMock()
        mock_session.refresh = AsyncMock()

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            # Call the method
            result = await TaskService.create_task(title, description, completed, user_id)

            # Assertions
            assert isinstance(result, Task)
            assert result.title == title
            assert result.description == description
            assert result.completed == completed
            assert result.user_id == user_id
            mock_session.add.assert_called_once()
            mock_session.commit.assert_called_once()

    async def test_get_task_by_id_found(self):
        """Test getting a task that exists."""
        task_id = uuid4()
        user_id = "test-user-id"

        mock_task = Task(
            id=task_id,
            title="Test Task",
            description="Test Description",
            completed=False,
            user_id=user_id
        )

        mock_result = MagicMock()
        mock_result.first.return_value = MagicMock(Task=mock_task)

        mock_session = AsyncMock()
        mock_session.execute.return_value = mock_result

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.get_task_by_id(task_id, user_id)

            assert result == mock_task
            mock_session.execute.assert_called_once()

    async def test_get_task_by_id_not_found(self):
        """Test getting a task that doesn't exist."""
        task_id = uuid4()
        user_id = "test-user-id"

        mock_result = MagicMock()
        mock_result.first.return_value = None

        mock_session = AsyncMock()
        mock_session.execute.return_value = mock_result

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.get_task_by_id(task_id, user_id)

            assert result is None

    async def test_get_tasks_for_user(self):
        """Test getting all tasks for a user."""
        user_id = "test-user-id"

        mock_tasks = [
            MagicMock(Task=MagicMock(
                id=uuid4(),
                title="Task 1",
                description="Description 1",
                completed=False,
                user_id=user_id
            )),
            MagicMock(Task=MagicMock(
                id=uuid4(),
                title="Task 2",
                description="Description 2",
                completed=True,
                user_id=user_id
            ))
        ]

        mock_result = MagicMock()
        mock_result.all.return_value = mock_tasks

        mock_session = AsyncMock()
        mock_session.execute.return_value = mock_result

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.get_tasks_for_user(user_id)

            assert len(result) == 2
            assert result[0].title == "Task 1"
            assert result[1].title == "Task 2"

    async def test_update_task_found(self):
        """Test updating a task that exists."""
        task_id = uuid4()
        user_id = "test-user-id"
        new_title = "Updated Title"

        existing_task = MagicMock(
            id=task_id,
            title="Old Title",
            description="Old Description",
            completed=False,
            user_id=user_id,
            updated_at=datetime.utcnow()
        )

        mock_result = MagicMock()
        mock_result.first.return_value = MagicMock(Task=existing_task)

        mock_session = AsyncMock()
        mock_session.commit = AsyncMock()
        mock_session.refresh = AsyncMock()

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.update_task(task_id, user_id, title=new_title)

            assert result == existing_task
            assert result.title == new_title
            mock_session.commit.assert_called_once()

    async def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        task_id = uuid4()
        user_id = "test-user-id"

        mock_result = MagicMock()
        mock_result.first.return_value = None

        mock_session = AsyncMock()

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.update_task(task_id, user_id, title="New Title")

            assert result is None

    async def test_delete_task_found(self):
        """Test deleting a task that exists."""
        task_id = uuid4()
        user_id = "test-user-id"

        mock_task = MagicMock(
            id=task_id,
            title="Test Task",
            description="Test Description",
            completed=False,
            user_id=user_id
        )

        mock_result = MagicMock()
        mock_result.first.return_value = MagicMock(Task=mock_task)

        mock_session = AsyncMock()
        mock_session.delete = MagicMock()
        mock_session.commit = AsyncMock()

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.delete_task(task_id, user_id)

            assert result is True
            mock_session.delete.assert_called_once()
            mock_session.commit.assert_called_once()

    async def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        task_id = uuid4()
        user_id = "test-user-id"

        mock_result = MagicMock()
        mock_result.first.return_value = None

        mock_session = AsyncMock()

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.delete_task(task_id, user_id)

            assert result is False

    async def test_toggle_task_completion(self):
        """Test toggling task completion status."""
        task_id = uuid4()
        user_id = "test-user-id"
        new_completed_status = True

        existing_task = MagicMock(
            id=task_id,
            title="Test Task",
            description="Test Description",
            completed=False,
            user_id=user_id,
            updated_at=datetime.utcnow()
        )

        mock_result = MagicMock()
        mock_result.first.return_value = MagicMock(Task=existing_task)

        mock_session = AsyncMock()
        mock_session.commit = AsyncMock()
        mock_session.refresh = AsyncMock()

        with patch("app.services.task_service.AsyncSessionLocal") as mock_session_local:
            mock_session_local.return_value.__aenter__.return_value = mock_session

            result = await TaskService.toggle_task_completion(task_id, user_id, new_completed_status)

            assert result == existing_task
            assert result.completed == new_completed_status
            mock_session.commit.assert_called_once()