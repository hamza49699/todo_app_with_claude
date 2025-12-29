"""
In-memory storage manager for tasks.

This module provides the TaskStorage class which manages the collection of tasks
with auto-incrementing IDs. All data is lost when the application exits.
"""

from typing import List, Optional
from src.models import Task


class TaskStorage:
    """
    In-memory storage for tasks with auto-incrementing IDs.

    All data is lost when the application exits (no persistence).
    """

    def __init__(self):
        """Initialize empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """
        Create and store a new task with auto-assigned ID.

        Args:
            title: Task title (required)
            description: Optional task description

        Returns:
            The newly created Task object
        """
        task = Task(
            id=self._next_id, title=title, description=description, status="incomplete"
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            task_id: The task ID to lookup

        Returns:
            Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all Task objects (may be empty)
        """
        return self._tasks.copy()  # Return copy to prevent external modification

    def update(self, task_id: int, **fields) -> bool:
        """
        Update specific fields of a task.

        Args:
            task_id: The task ID to update
            **fields: Keyword arguments for fields to update
                     (title, description, status)

        Returns:
            True if task was found and updated, False otherwise
        """
        task = self.get(task_id)
        if task is None:
            return False

        # Update only provided fields
        if "title" in fields:
            task.title = fields["title"]
        if "description" in fields:
            task.description = fields["description"]
        if "status" in fields:
            task.status = fields["status"]

        return True

    def remove(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if task was found and deleted, False otherwise
        """
        task = self.get(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def count(self) -> int:
        """
        Return total number of tasks.

        Returns:
            Number of tasks currently stored
        """
        return len(self._tasks)
