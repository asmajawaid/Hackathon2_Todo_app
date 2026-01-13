"""Task Service Layer for Business Logic."""

import logging
from typing import Optional, List
from uuid import UUID
from sqlmodel import select
from sqlalchemy.exc import IntegrityError
from ..database.models import Task, TaskCreate, TaskUpdate
from ..database.connection import AsyncSessionLocal
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime

# Set up logger
logger = logging.getLogger(__name__)


class TaskService:
    """Service class to handle task-related business logic."""

    @staticmethod
    async def create_task(title: str, description: Optional[str], completed: bool, user_id: str) -> Task:
        """
        Create a new task for a user.

        Args:
            title: Task title
            description: Optional task description
            completed: Completion status
            user_id: ID of the user creating the task

        Returns:
            Created Task object
        """
        logger.info(f"Creating new task for user {user_id}")
        async with AsyncSessionLocal() as session:
            task = Task(
                title=title,
                description=description,
                completed=completed,
                user_id=user_id
            )
            session.add(task)
            await session.commit()
            await session.refresh(task)
            logger.info(f"Successfully created task {task.id} for user {user_id}")
            return task

    @staticmethod
    async def get_task_by_id(task_id: UUID, user_id: str) -> Optional[Task]:
        """
        Retrieve a task by its ID for a specific user.

        Args:
            task_id: UUID of the task to retrieve
            user_id: ID of the user requesting the task

        Returns:
            Task object if found and belongs to user, None otherwise
        """
        logger.info(f"Retrieving task {task_id} for user {user_id}")
        async with AsyncSessionLocal() as session:
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            result = await session.execute(statement)
            task = result.first()
            if task:
                logger.info(f"Successfully retrieved task {task_id} for user {user_id}")
            else:
                logger.info(f"Task {task_id} not found for user {user_id}")
            return task.Task if task else None

    @staticmethod
    async def get_tasks_for_user(user_id: str) -> List[Task]:
        """
        Retrieve all tasks for a specific user.

        Args:
            user_id: ID of the user whose tasks to retrieve

        Returns:
            List of Task objects belonging to the user
        """
        logger.info(f"Retrieving all tasks for user {user_id}")
        async with AsyncSessionLocal() as session:
            statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
            result = await session.execute(statement)
            tasks = result.all()
            task_list = [task.Task for task in tasks]
            logger.info(f"Successfully retrieved {len(task_list)} tasks for user {user_id}")
            return task_list

    @staticmethod
    async def update_task(task_id: UUID, user_id: str, **kwargs) -> Optional[Task]:
        """
        Update a task for a user.

        Args:
            task_id: UUID of the task to update
            user_id: ID of the user updating the task
            **kwargs: Fields to update

        Returns:
            Updated Task object if found and belongs to user, None otherwise
        """
        logger.info(f"Updating task {task_id} for user {user_id} with data: {kwargs}")
        async with AsyncSessionLocal() as session:
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            result = await session.execute(statement)
            task = result.first()

            if task:
                task = task.Task
                for key, value in kwargs.items():
                    if hasattr(task, key) and value is not None:
                        setattr(task, key, value)

                task.updated_at = datetime.utcnow()
                await session.commit()
                await session.refresh(task)
                logger.info(f"Successfully updated task {task_id} for user {user_id}")
                return task
            else:
                logger.info(f"Task {task_id} not found for user {user_id}, update failed")
                return None

    @staticmethod
    async def delete_task(task_id: UUID, user_id: str) -> bool:
        """
        Delete a task for a user.

        Args:
            task_id: UUID of the task to delete
            user_id: ID of the user deleting the task

        Returns:
            True if task was found and deleted, False otherwise
        """
        logger.info(f"Deleting task {task_id} for user {user_id}")
        async with AsyncSessionLocal() as session:
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            result = await session.execute(statement)
            task = result.first()

            if task:
                await session.delete(task.Task)
                await session.commit()
                logger.info(f"Successfully deleted task {task_id} for user {user_id}")
                return True
            else:
                logger.info(f"Task {task_id} not found for user {user_id}, delete failed")
                return False

    @staticmethod
    async def toggle_task_completion(task_id: UUID, user_id: str, completed: bool) -> Optional[Task]:
        """
        Toggle the completion status of a task.

        Args:
            task_id: UUID of the task to update
            user_id: ID of the user updating the task
            completed: New completion status

        Returns:
            Updated Task object if found and belongs to user, None otherwise
        """
        logger.info(f"Toggling completion status for task {task_id} for user {user_id}, setting to {completed}")
        result = await TaskService.update_task(task_id, user_id, completed=completed)
        if result:
            logger.info(f"Successfully toggled completion status for task {task_id} for user {user_id}")
        else:
            logger.info(f"Failed to toggle completion status for task {task_id} for user {user_id}")
        return result