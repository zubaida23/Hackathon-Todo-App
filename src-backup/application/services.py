from typing import List, Optional, Union
from src.domain.models import Task
from src.domain.validators import validate_task_data
from src.application.repositories import TaskRepository


class TodoService:
    """Main service orchestrating all todo operations."""

    def __init__(self, task_repository: TaskRepository):
        """
        Initialize the service with a task repository.

        Args:
            task_repository: Implementation of TaskRepository interface
        """
        self._task_repository = task_repository

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            The created task

        Raises:
            ValueError: If task data is invalid
        """
        is_valid, errors = validate_task_data(title, description)
        if not is_valid:
            raise ValueError("; ".join(errors))

        # Create a temporary task to validate
        temp_task = Task(id=0, title=title, description=description, completed=False)
        return self._task_repository.add(temp_task)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all tasks
        """
        return self._task_repository.get_all()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self._task_repository.get_by_id(task_id)

    def get_tasks_by_status(self, completed: bool) -> List[Task]:
        """
        Get tasks by completion status.

        Args:
            completed: The completion status to filter by

        Returns:
            List of tasks with specified completion status
        """
        return self._task_repository.get_by_status(completed)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Union[Task, None]:
        """
        Update a task.

        Args:
            task_id: The ID of the task to update
            title: Optional new title
            description: Optional new description

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        # Get the existing task
        existing_task = self._task_repository.get_by_id(task_id)
        if existing_task is None:
            return None

        # Use existing values if not provided
        new_title = title if title is not None else existing_task.title
        new_description = description if description is not None else existing_task.description

        # Validate the new data
        is_valid, errors = validate_task_data(new_title, new_description)
        if not is_valid:
            raise ValueError("; ".join(errors))

        # Update the task
        updated_task = Task(
            id=existing_task.id,
            title=new_title,
            description=new_description,
            completed=existing_task.completed,
            created_at=existing_task.created_at,
            updated_at=existing_task.updated_at  # Will be updated in the repository
        )

        return self._task_repository.update(updated_task)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        return self._task_repository.delete(task_id)

    def mark_task_complete(self, task_id: int) -> Union[Task, None]:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        task = self._task_repository.get_by_id(task_id)
        if task is None:
            return None

        task.mark_complete()
        return self._task_repository.update(task)

    def mark_task_incomplete(self, task_id: int) -> Union[Task, None]:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        task = self._task_repository.get_by_id(task_id)
        if task is None:
            return None

        task.mark_incomplete()
        return self._task_repository.update(task)