"""
TodoList class for the Todo In-Memory Python Console App.

This module defines the TodoList class which manages a collection of Task objects.
"""

from typing import List, Optional
from task import Task


class TodoList:
    """
    Manages a collection of Task objects with methods for common todo operations.
    """

    def __init__(self):
        """
        Initialize an empty TodoList with an internal storage and ID counter.
        """
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the todo list with a unique ID.

        Args:
            title (str): Title of the task
            description (str): Optional description of the task

        Returns:
            Task: The newly created Task object
        """
        task = Task(task_id=self._next_id, title=title, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): ID of the task to delete

        Returns:
            bool: True if task was found and deleted, False otherwise
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False

    def update_task(self, task_id: int, **updates) -> bool:
        """
        Update a task by its ID with the provided attributes.

        Args:
            task_id (int): ID of the task to update
            **updates: Attributes to update (title, description, completed)

        Returns:
            bool: True if task was found and updated, False otherwise
        """
        task = self.get_task(task_id)
        if task:
            for attr, value in updates.items():
                if hasattr(task, attr):
                    setattr(task, attr, value)
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task by its ID.

        Args:
            task_id (int): ID of the task to mark as complete/incomplete

        Returns:
            bool: True if task was found and updated, False otherwise
        """
        task = self.get_task(task_id)
        if task:
            task.completed = not task.completed
            return True
        return False

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the todo list.

        Returns:
            List[Task]: List of all Task objects
        """
        return self._tasks.copy()

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id (int): ID of the task to retrieve

        Returns:
            Optional[Task]: Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available task ID
        """
        return self._next_id