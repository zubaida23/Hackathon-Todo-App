# Todo Application - API Contract

## Overview
This document defines the API contract for the Todo application, specifying the interface between different layers of the application. The contract outlines the methods, parameters, return values, and error conditions for all core operations.

## Domain Layer Contracts

### Task Entity Interface
```python
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None
    updated_at: datetime = None

    def mark_complete(self) -> None:
        """Mark the task as complete and update the timestamp."""
        pass

    def mark_incomplete(self) -> None:
        """Mark the task as incomplete and update the timestamp."""
        pass

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update task properties and update the timestamp."""
        pass
```

### Validation Functions
```python
def validate_task_title(title: str) -> bool:
    """
    Validate task title requirements.

    Args:
        title: The task title to validate

    Returns:
        True if valid, False otherwise
    """
    pass

def validate_task_description(description: Optional[str]) -> bool:
    """
    Validate task description requirements.

    Args:
        description: The task description to validate (can be None)

    Returns:
        True if valid, False otherwise
    """
    pass

def validate_task_data(title: str, description: Optional[str] = None) -> tuple[bool, list[str]]:
    """
    Validate all task data and return validation result with error messages.

    Args:
        title: The task title to validate
        description: The task description to validate (optional)

    Returns:
        A tuple of (is_valid, list_of_error_messages)
    """
    pass
```

## Application Layer Contracts

### Repository Interface
```python
from abc import ABC, abstractmethod
from typing import List, Optional
from domain.models import Task

class TaskRepository(ABC):
    """Abstract interface for task data access operations."""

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

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        pass

    def get_all(self) -> List[Task]:
        """
        Retrieve all tasks.

        Returns:
            List of all tasks in the repository
        """
        pass

    def update(self, task: Task) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task: The task with updated data

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        pass

    def delete(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        pass

    def get_by_status(self, completed: bool) -> List[Task]:
        """
        Retrieve tasks by completion status.

        Args:
            completed: Boolean indicating completion status to filter by

        Returns:
            List of tasks with the specified completion status
        """
        pass
```

### Use Case Interfaces
```python
from abc import ABC, abstractmethod
from typing import List, Optional, Union
from domain.models import Task

class AddTaskUseCase(ABC):
    """Interface for adding tasks."""

    @abstractmethod
    def execute(self, title: str, description: Optional[str] = None) -> Task:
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
        pass

class ViewTasksUseCase(ABC):
    """Interface for viewing tasks."""

    @abstractmethod
    def execute(self, completed: Optional[bool] = None) -> List[Task]:
        """
        View tasks with optional filtering.

        Args:
            completed: Optional filter for completion status (None = all tasks)

        Returns:
            List of tasks matching the criteria
        """
        pass

class UpdateTaskUseCase(ABC):
    """Interface for updating tasks."""

    @abstractmethod
    def execute(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Union[Task, None]:
        """
        Update a task.

        Args:
            task_id: The ID of the task to update
            title: Optional new title
            description: Optional new description

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        pass

class DeleteTaskUseCase(ABC):
    """Interface for deleting tasks."""

    @abstractmethod
    def execute(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        pass

class MarkTaskCompleteUseCase(ABC):
    """Interface for marking tasks as complete/incomplete."""

    @abstractmethod
    def execute(self, task_id: int, completed: bool) -> Union[Task, None]:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id: The ID of the task to update
            completed: Whether the task should be marked as complete

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        pass
```

### Todo Service Interface
```python
from typing import List, Optional, Union

class TodoService:
    """Main service orchestrating all todo operations."""

    def __init__(self, task_repository: TaskRepository):
        """
        Initialize the service with a task repository.

        Args:
            task_repository: Implementation of TaskRepository interface
        """
        pass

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
        pass

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List of all tasks
        """
        pass

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        pass

    def get_tasks_by_status(self, completed: bool) -> List[Task]:
        """
        Get tasks by completion status.

        Args:
            completed: The completion status to filter by

        Returns:
            List of tasks with specified completion status
        """
        pass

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
        pass

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if deletion was successful, False otherwise
        """
        pass

    def mark_task_complete(self, task_id: int) -> Union[Task, None]:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        pass

    def mark_task_incomplete(self, task_id: int) -> Union[Task, None]:
        """
        Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            The updated task if successful, None if task doesn't exist
        """
        pass
```

## CLI Layer Contracts

### CLI Command Interface
```python
from typing import Optional

class TodoCLI:
    """Command-line interface for the todo application."""

    def __init__(self, todo_service: TodoService):
        """
        Initialize CLI with a todo service.

        Args:
            todo_service: The service to handle business logic
        """
        pass

    def run(self, args: Optional[list] = None) -> int:
        """
        Run the CLI application.

        Args:
            args: Command-line arguments (for testing, uses sys.argv if None)

        Returns:
            Exit code (0 for success, non-zero for errors)
        """
        pass

    def add_task(self, title: str, description: Optional[str] = None) -> str:
        """
        Add a new task via CLI.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            Success message or error message
        """
        pass

    def list_tasks(self, completed: Optional[bool] = None) -> str:
        """
        List tasks via CLI.

        Args:
            completed: Optional filter for completion status

        Returns:
            Formatted string of tasks or error message
        """
        pass

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> str:
        """
        Update a task via CLI.

        Args:
            task_id: The ID of the task to update
            title: Optional new title
            description: Optional new description

        Returns:
            Success message or error message
        """
        pass

    def delete_task(self, task_id: int) -> str:
        """
        Delete a task via CLI.

        Args:
            task_id: The ID of the task to delete

        Returns:
            Success message or error message
        """
        pass

    def complete_task(self, task_id: int) -> str:
        """
        Mark a task as complete via CLI.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            Success message or error message
        """
        pass

    def incomplete_task(self, task_id: int) -> str:
        """
        Mark a task as incomplete via CLI.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            Success message or error message
        """
        pass
```

## Error Handling Contract

### Expected Error Types
1. **ValueError**: Invalid input data (e.g., empty title, invalid ID)
2. **KeyError**: Task not found when trying to access by ID
3. **TypeError**: Incorrect data type passed to functions

### Error Response Format
All error responses should follow this format:
- Return `None` when a resource is not found
- Raise `ValueError` with descriptive message for invalid input
- Return `False` for operations that fail due to non-existent resources

## Validation Contract

### Input Validation Requirements
- **Task Title**: Required, 1-255 characters, non-empty string
- **Task Description**: Optional, up to 1000 characters
- **Task ID**: Positive integer, must exist in repository
- **Completion Status**: Boolean value (True/False)

### Validation Response
- Functions should validate inputs before processing
- Invalid inputs should raise `ValueError` with descriptive message
- Validation should occur at the application layer before business logic execution