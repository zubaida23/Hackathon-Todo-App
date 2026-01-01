from typing import List, Optional, Dict
from datetime import datetime
from src.domain.models import Task
from src.application.repositories import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    """In-memory implementation of TaskRepository using Python dictionary."""

    def __init__(self):
        """Initialize the in-memory storage and ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """
        Add a new task with auto-generated ID.

        Args:
            task: The task to add

        Returns:
            The added task with assigned ID
        """
        task_id = self._next_id
        self._next_id += 1

        # Create a new task with the assigned ID
        new_task = Task(
            id=task_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            created_at=datetime.now(),
            updated_at=datetime.now()
        )

        self._tasks[task_id] = new_task
        return new_task

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID."""
        return self._tasks.get(task_id)

    def get_all(self) -> List[Task]:
        """Retrieve all tasks."""
        return list(self._tasks.values())

    def update(self, task: Task) -> Optional[Task]:
        """Update an existing task."""
        if task.id not in self._tasks:
            return None

        # Update the timestamp
        task.updated_at = datetime.now()
        self._tasks[task.id] = task
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def get_by_status(self, completed: bool) -> List[Task]:
        """Retrieve tasks by completion status."""
        return [task for task in self._tasks.values() if task.completed == completed]

    def get_next_id(self) -> int:
        """Get the next available ID (for testing purposes)."""
        return self._next_id