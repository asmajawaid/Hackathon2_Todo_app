"""Pydantic Models for Task API Requests/Responses."""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID


class TaskCreateRequest(BaseModel):
    """Request model for creating a new task."""
    title: str
    description: Optional[str] = None
    completed: bool = False


class TaskUpdateRequest(BaseModel):
    """Request model for updating an existing task."""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class TaskToggleCompletionRequest(BaseModel):
    """Request model for toggling task completion status."""
    completed: bool


class TaskResponse(BaseModel):
    """Response model for a task."""
    id: UUID
    title: str
    description: Optional[str]
    completed: bool
    user_id: str
    created_at: datetime
    updated_at: datetime


class TaskListResponse(BaseModel):
    """Response model for a list of tasks."""
    tasks: list[TaskResponse]