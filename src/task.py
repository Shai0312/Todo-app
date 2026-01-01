"""
Task class for the Todo In-Memory Python Console App.

This module defines the Task class which represents a single todo item
with attributes for id, title, description, and completion status.
"""

from typing import Union
from constants import STATUS_COMPLETE, STATUS_INCOMPLETE


class Task:
    """
    Represents a single todo item with id, title, description, and completion status.
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Optional description of the task
            completed (bool): Whether the task is completed (default: False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        """
        Return a string representation of the task with status indicator.

        Returns:
            str: Formatted string with status indicator, ID, title, and description
        """
        status = STATUS_COMPLETE if self.completed else STATUS_INCOMPLETE
        return f"{status} {self.id}. {self.title}\n   Description: {self.description or 'No description'}"

    def __repr__(self) -> str:
        """
        Return a detailed string representation of the task.

        Returns:
            str: Detailed representation for debugging purposes
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary containing task attributes
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed
        }

    @classmethod
    def from_dict(cls, data: dict):
        """
        Create a Task instance from a dictionary.

        Args:
            data (dict): Dictionary containing task attributes

        Returns:
            Task: New Task instance
        """
        return cls(
            task_id=data['id'],
            title=data['title'],
            description=data.get('description', ''),
            completed=data.get('completed', False)
        )