"""
Data models for the Todo App.

This module defines the core Task entity used throughout the application.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique identifier (auto-assigned, immutable)
        title: Brief task description (required)
        description: Optional detailed information
        status: Completion state ('incomplete' or 'complete')
    """

    id: int
    title: str
    description: str = ""
    status: str = "incomplete"

    def is_complete(self) -> bool:
        """
        Check if task is marked complete.

        Returns:
            True if status is 'complete', False otherwise
        """
        return self.status == "complete"

    def display_status(self) -> str:
        """
        Return visual status indicator for display.

        Returns:
            '[x]' if complete, '[ ]' if incomplete
        """
        return "[x]" if self.is_complete() else "[ ]"
