from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.models import Task


class TaskRepository(ABC):
    """Abstract interface for task data access operations."""

    @abstractmethod
    def add(self, task: Task) -> Task:
        """
        Add a new task to the repository.

        Args:
            task: The task to add

        Returns:
            The added task with assigned ID

        Raises:
            ValueError: If task data is invalid
        """
        pass

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        pass

    @abstractmethod
    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all tasks in the repository
        """
        pass

    @abstractmethod
    def update(self, task: Task) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task: The task with updated data

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        pass

    @abstractmethod
    def delete(self, task_id: int) -> bool:
        """
        Delete a task by ID. Returns True if successful.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        pass

    @abstractmethod
    def get_by_status(self, completed: bool) -> List[Task]:
        """
        Retrieve tasks by completion status.

        Args:
            completed: Boolean indicating completion status to filter by

        Returns:
            List of tasks with the specified completion status
        """
        pass