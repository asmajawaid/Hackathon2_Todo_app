"""Task API Routes for Todo Backend."""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from uuid import UUID
from ...database.models import TaskRead, TaskUpdate
from ...schemas.task import TaskCreateRequest, TaskUpdateRequest, TaskToggleCompletionRequest, TaskResponse, TaskListResponse
from ...services.task_service import TaskService
from ..deps import get_current_user
from ...constants import (
    HTTP_401_UNAUTHORIZED, HTTP_403_FORBIDDEN, HTTP_404_NOT_FOUND,
    INVALID_TOKEN_ERROR_CODE, INSUFFICIENT_PERMISSIONS_ERROR_CODE,
    RESOURCE_NOT_FOUND_ERROR_CODE
)

router = APIRouter()


@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    task_request: TaskCreateRequest,
    current_user_id: str = Depends(get_current_user)
):
    """
    Create a new task for the authenticated user.

    Args:
        task_request: Task creation request with title, description, and completion status
        current_user_id: ID of the authenticated user (extracted from JWT)

    Returns:
        Created task with all details
    """
    # Create the task with the authenticated user's ID
    task = await TaskService.create_task(
        title=task_request.title,
        description=task_request.description,
        completed=task_request.completed,
        user_id=current_user_id
    )

    return task


@router.get("/tasks", response_model=List[TaskResponse])
async def get_user_tasks(
    current_user_id: str = Depends(get_current_user)
):
    """
    Retrieve all tasks for the authenticated user.

    Args:
        current_user_id: ID of the authenticated user (extracted from JWT)

    Returns:
        List of tasks belonging to the authenticated user
    """
    tasks = await TaskService.get_tasks_for_user(current_user_id)
    return tasks


@router.get("/tasks/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: UUID,
    current_user_id: str = Depends(get_current_user)
):
    """
    Retrieve a specific task by ID for the authenticated user.

    Args:
        task_id: UUID of the task to retrieve
        current_user_id: ID of the authenticated user (extracted from JWT)

    Returns:
        Task details if the task belongs to the authenticated user

    Raises:
        HTTPException: If task doesn't exist or doesn't belong to the user
    """
    task = await TaskService.get_task_by_id(task_id, current_user_id)

    if not task:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user",
            headers={"X-Error-Code": RESOURCE_NOT_FOUND_ERROR_CODE}
        )

    return task


@router.put("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: UUID,
    task_request: TaskUpdateRequest,
    current_user_id: str = Depends(get_current_user)
):
    """
    Update a specific task by ID for the authenticated user.

    Args:
        task_id: UUID of the task to update
        task_request: Task update request with fields to update
        current_user_id: ID of the authenticated user (extracted from JWT)

    Returns:
        Updated task details if the task belongs to the authenticated user

    Raises:
        HTTPException: If task doesn't exist or doesn't belong to the user
    """
    # Prepare update data by extracting non-None values
    update_data = {}
    if task_request.title is not None:
        update_data["title"] = task_request.title
    if task_request.description is not None:
        update_data["description"] = task_request.description
    if task_request.completed is not None:
        update_data["completed"] = task_request.completed

    updated_task = await TaskService.update_task(task_id, current_user_id, **update_data)

    if not updated_task:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user",
            headers={"X-Error-Code": RESOURCE_NOT_FOUND_ERROR_CODE}
        )

    return updated_task


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: UUID,
    current_user_id: str = Depends(get_current_user)
):
    """
    Delete a specific task by ID for the authenticated user.

    Args:
        task_id: UUID of the task to delete
        current_user_id: ID of the authenticated user (extracted from JWT)

    Raises:
        HTTPException: If task doesn't exist or doesn't belong to the user
    """
    deleted = await TaskService.delete_task(task_id, current_user_id)

    if not deleted:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user",
            headers={"X-Error-Code": RESOURCE_NOT_FOUND_ERROR_CODE}
        )


@router.patch("/tasks/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    task_id: UUID,
    completion_request: TaskToggleCompletionRequest,
    current_user_id: str = Depends(get_current_user)
):
    """
    Toggle the completion status of a specific task for the authenticated user.

    Args:
        task_id: UUID of the task to update
        completion_request: Request with new completion status
        current_user_id: ID of the authenticated user (extracted from JWT)

    Returns:
        Updated task with new completion status if the task belongs to the authenticated user

    Raises:
        HTTPException: If task doesn't exist or doesn't belong to the user
    """
    updated_task = await TaskService.toggle_task_completion(task_id, current_user_id, completion_request.completed)

    if not updated_task:
        raise HTTPException(
            status_code=HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user",
            headers={"X-Error-Code": RESOURCE_NOT_FOUND_ERROR_CODE}
        )

    return updated_task