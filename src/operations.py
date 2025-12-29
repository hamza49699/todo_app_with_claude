"""
Business logic layer for task operations.

This module provides high-level CRUD operations with validation,
acting as an interface between the UI and storage layers.
"""

from typing import List, Optional
from src.models import Task
from src.storage import TaskStorage

# Module-level storage instance (singleton pattern for Phase 1)
_storage = TaskStorage()


def create_task(title: str, description: str = "") -> Task:
    """
    Create a new task with validation.

    Args:
        title: Task title (required, non-empty)
        description: Optional task description

    Returns:
        The newly created Task

    Raises:
        ValueError: If title is empty or whitespace-only
    """
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")

    description = description.strip()
    return _storage.add(title, description)


def list_tasks() -> List[Task]:
    """
    Get all tasks.

    Returns:
        List of all Task objects (may be empty)
    """
    return _storage.get_all()


def get_task(task_id: int) -> Optional[Task]:
    """
    Retrieve a specific task by ID.

    Args:
        task_id: The task ID

    Returns:
        Task if found, None otherwise
    """
    return _storage.get(task_id)


def update_task(
    task_id: int,
    title: Optional[str] = None,
    description: Optional[str] = None,
    status: Optional[str] = None,
) -> bool:
    """
    Update one or more fields of a task.

    Args:
        task_id: The task ID to update
        title: New title (if provided)
        description: New description (if provided)
        status: New status (if provided, must be 'complete' or 'incomplete')

    Returns:
        True if task was updated, False if task not found

    Raises:
        ValueError: If title is empty or status is invalid
    """
    # Validate inputs
    if title is not None:
        title = title.strip()
        if not title:
            raise ValueError("Task title cannot be empty")

    if status is not None:
        if status not in ("complete", "incomplete"):
            raise ValueError("Status must be 'complete' or 'incomplete'")

    # Build update dict (only non-None values)
    updates = {}
    if title is not None:
        updates["title"] = title
    if description is not None:
        updates["description"] = description.strip()
    if status is not None:
        updates["status"] = status

    return _storage.update(task_id, **updates)


def delete_task(task_id: int) -> bool:
    """
    Delete a task.

    Args:
        task_id: The task ID to delete

    Returns:
        True if deleted, False if task not found
    """
    return _storage.remove(task_id)


def toggle_task_status(task_id: int) -> bool:
    """
    Toggle task completion status (incomplete <-> complete).

    Args:
        task_id: The task ID to toggle

    Returns:
        True if toggled, False if task not found
    """
    task = _storage.get(task_id)
    if task is None:
        return False

    new_status = "complete" if task.status == "incomplete" else "incomplete"
    return _storage.update(task_id, status=new_status)


def task_count() -> int:
    """
    Return total number of tasks.

    Returns:
        Number of tasks currently stored
    """
    return _storage.count()
