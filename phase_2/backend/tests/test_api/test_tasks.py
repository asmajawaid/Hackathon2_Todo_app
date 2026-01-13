"""API Tests for Task Endpoints."""

import pytest
from httpx import AsyncClient
from uuid import uuid4
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
from app.main import app
from app.database.models import Task


@pytest.fixture
def client():
    """Create a test client for the FastAPI app."""
    with TestClient(app) as test_client:
        yield test_client


@pytest.mark.asyncio
async def test_create_task_success():
    """Test successful task creation with valid JWT token."""
    # Mock the JWT token validation
    fake_user_id = "test-user-id"
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    # Create test data
    task_data = {
        "title": "Test Task",
        "description": "Test Description",
        "completed": False
    }

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.create_task") as mock_create_task:

        # Mock the token verification to return valid payload
        mock_verify_token.return_value = mock_token_payload

        # Mock the task creation to return a task object
        mock_task = Task(
            id=uuid4(),
            title=task_data["title"],
            description=task_data["description"],
            completed=task_data["completed"],
            user_id=fake_user_id
        )
        mock_create_task.return_value = mock_task

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.post(
                "/api/tasks",
                json=task_data,
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 201
        response_data = response.json()
        assert response_data["title"] == task_data["title"]
        assert response_data["description"] == task_data["description"]
        assert response_data["completed"] == task_data["completed"]
        assert response_data["user_id"] == fake_user_id


@pytest.mark.asyncio
async def test_get_user_tasks_success():
    """Test successful retrieval of user's tasks."""
    fake_user_id = "test-user-id"
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    # Create mock tasks
    mock_tasks = [
        Task(
            id=uuid4(),
            title="Task 1",
            description="Description 1",
            completed=False,
            user_id=fake_user_id
        ),
        Task(
            id=uuid4(),
            title="Task 2",
            description="Description 2",
            completed=True,
            user_id=fake_user_id
        )
    ]

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.get_tasks_for_user") as mock_get_tasks:

        mock_verify_token.return_value = mock_token_payload
        mock_get_tasks.return_value = mock_tasks

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get(
                "/api/tasks",
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) == 2
        assert response_data[0]["title"] == "Task 1"
        assert response_data[1]["title"] == "Task 2"


@pytest.mark.asyncio
async def test_get_empty_task_list():
    """Test successful retrieval of an empty task list."""
    fake_user_id = "test-user-id"
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    # Mock empty task list
    mock_tasks = []

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.get_tasks_for_user") as mock_get_tasks:

        mock_verify_token.return_value = mock_token_payload
        mock_get_tasks.return_value = mock_tasks

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get(
                "/api/tasks",
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 200
        response_data = response.json()
        assert len(response_data) == 0


@pytest.mark.asyncio
async def test_get_specific_task_success():
    """Test successful retrieval of a specific task."""
    fake_user_id = "test-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    mock_task = Task(
        id=uuid4(),
        title="Test Task",
        description="Test Description",
        completed=False,
        user_id=fake_user_id
    )

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.get_task_by_id") as mock_get_task:

        mock_verify_token.return_value = mock_token_payload
        mock_get_task.return_value = mock_task

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get(
                f"/api/tasks/{fake_task_id}",
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["title"] == "Test Task"


@pytest.mark.asyncio
async def test_user_data_isolation():
    """Test that a user cannot access another user's tasks."""
    fake_user_id = "test-user-id"
    fake_other_user_id = "other-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    # Create a task that belongs to a different user
    other_users_task = Task(
        id=uuid4(),
        title="Other User's Task",
        description="This should not be accessible",
        completed=False,
        user_id=fake_other_user_id  # Different user
    )

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.get_task_by_id") as mock_get_task:

        mock_verify_token.return_value = mock_token_payload
        # Return None to simulate that the task doesn't belong to the current user
        mock_get_task.return_value = None

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.get(
                f"/api/tasks/{fake_task_id}",
                headers={"Authorization": f"Bearer fake-token"}
            )

        # Should return 404 since the task doesn't belong to the current user
        assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_task_success():
    """Test successful update of a task."""
    fake_user_id = "test-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    updated_task = Task(
        id=uuid4(),
        title="Updated Task",
        description="Updated Description",
        completed=True,
        user_id=fake_user_id
    )

    update_data = {
        "title": "Updated Task",
        "description": "Updated Description",
        "completed": True
    }

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.update_task") as mock_update_task:

        mock_verify_token.return_value = mock_token_payload
        mock_update_task.return_value = updated_task

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.put(
                f"/api/tasks/{fake_task_id}",
                json=update_data,
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["title"] == "Updated Task"
        assert response_data["completed"] is True


@pytest.mark.asyncio
async def test_unauthorized_task_update():
    """Test that a user cannot update another user's task."""
    fake_user_id = "test-user-id"
    fake_other_user_id = "other-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    update_data = {
        "title": "Updated Task",
        "description": "Updated Description",
        "completed": True
    }

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.update_task") as mock_update_task:

        mock_verify_token.return_value = mock_token_payload
        # Return None to simulate that the task doesn't belong to the current user
        mock_update_task.return_value = None

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.put(
                f"/api/tasks/{fake_task_id}",
                json=update_data,
                headers={"Authorization": f"Bearer fake-token"}
            )

        # Should return 404 since the task doesn't belong to the current user
        assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_task_success():
    """Test successful deletion of a task."""
    fake_user_id = "test-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.delete_task") as mock_delete_task:

        mock_verify_token.return_value = mock_token_payload
        mock_delete_task.return_value = True

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.delete(
                f"/api/tasks/{fake_task_id}",
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 204


@pytest.mark.asyncio
async def test_unauthorized_task_deletion():
    """Test that a user cannot delete another user's task."""
    fake_user_id = "test-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.delete_task") as mock_delete_task:

        mock_verify_token.return_value = mock_token_payload
        # Return False to simulate that the task doesn't belong to the current user
        mock_delete_task.return_value = False

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.delete(
                f"/api/tasks/{fake_task_id}",
                headers={"Authorization": f"Bearer fake-token"}
            )

        # Should return 404 since the task doesn't belong to the current user
        assert response.status_code == 404


@pytest.mark.asyncio
async def test_toggle_task_completion_success():
    """Test successful toggling of task completion status."""
    fake_user_id = "test-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    toggled_task = Task(
        id=uuid4(),
        title="Test Task",
        description="Test Description",
        completed=True,
        user_id=fake_user_id
    )

    completion_data = {"completed": True}

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.toggle_task_completion") as mock_toggle_task:

        mock_verify_token.return_value = mock_token_payload
        mock_toggle_task.return_value = toggled_task

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.patch(
                f"/api/tasks/{fake_task_id}/complete",
                json=completion_data,
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["completed"] is True


@pytest.mark.asyncio
async def test_toggle_task_completion_to_incomplete():
    """Test successful toggling of task completion status to incomplete."""
    fake_user_id = "test-user-id"
    fake_task_id = str(uuid4())
    mock_token_payload = {"user_id": fake_user_id, "exp": 9999999999}

    toggled_task = Task(
        id=uuid4(),
        title="Test Task",
        description="Test Description",
        completed=False,
        user_id=fake_user_id
    )

    completion_data = {"completed": False}

    with patch("app.api.deps.verify_token") as mock_verify_token, \
         patch("app.services.task_service.TaskService.toggle_task_completion") as mock_toggle_task:

        mock_verify_token.return_value = mock_token_payload
        mock_toggle_task.return_value = toggled_task

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.patch(
                f"/api/tasks/{fake_task_id}/complete",
                json=completion_data,
                headers={"Authorization": f"Bearer fake-token"}
            )

        assert response.status_code == 200
        response_data = response.json()
        assert response_data["completed"] is False


@pytest.mark.asyncio
async def test_unauthorized_access():
    """Test that unauthorized access is properly rejected."""
    task_data = {
        "title": "Test Task",
        "description": "Test Description",
        "completed": False
    }

    with patch("app.api.deps.verify_token") as mock_verify_token:
        # Mock an invalid token
        mock_verify_token.return_value = None

        async with AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.post(
                "/api/tasks",
                json=task_data,
                headers={"Authorization": f"Bearer invalid-token"}
            )

        assert response.status_code == 401