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
            priority=getattr(task, 'priority', 'medium'),  # Handle backward compatibility
            category=getattr(task, 'category', None),
            due_date=getattr(task, 'due_date', None),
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

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title or description (case-insensitive).

        Args:
            keyword: The keyword to search for

        Returns:
            List of tasks that match the search criteria
        """
        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self._tasks.values():
            # Check if keyword is in title or description (case-insensitive)
            title_match = keyword_lower in task.title.lower() if task.title else False
            desc_match = (keyword_lower in task.description.lower()
                         if task.description else False)

            if title_match or desc_match:
                matching_tasks.append(task)

        return matching_tasks

    def filter_tasks(self, filters: Dict[str, any]) -> List[Task]:
        """
        Filter tasks by multiple criteria.

        Args:
            filters: Dictionary containing filter criteria

        Returns:
            List of tasks that match all filter criteria (AND operation)
        """
        filtered_tasks = list(self._tasks.values())

        # Apply status filter
        if 'status' in filters:
            status = filters['status']
            filtered_tasks = [task for task in filtered_tasks if task.completed == status]

        # Apply priority filter
        if 'priority' in filters:
            priority = filters['priority']
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]

        # Apply category filter
        if 'category' in filters:
            category = filters['category']
            filtered_tasks = [task for task in filtered_tasks if task.category == category]

        # Apply due date before filter
        if 'due_date_before' in filters:
            due_date_before = filters['due_date_before']
            filtered_tasks = [task for task in filtered_tasks
                             if task.due_date and task.due_date <= due_date_before]

        # Apply due date after filter
        if 'due_date_after' in filters:
            due_date_after = filters['due_date_after']
            filtered_tasks = [task for task in filtered_tasks
                             if task.due_date and task.due_date >= due_date_after]

        return filtered_tasks

    def sort_tasks(self, sort_by: str, ascending: bool = True) -> List[Task]:
        """
        Sort tasks by specified field.

        Args:
            sort_by: Field to sort by (e.g., 'title', 'priority', 'due_date', 'created_at', 'status')
            ascending: Sort direction (default: True)

        Returns:
            List of tasks sorted by the specified field
        """
        # Get all tasks to sort
        all_tasks = list(self._tasks.values())

        # Define priority order for sorting
        priority_order = {'high': 0, 'medium': 1, 'low': 2}

        # Define sort key function based on sort_by field
        if sort_by == 'priority':
            def sort_key(task):
                return priority_order.get(task.priority, 1)  # Default to medium if invalid
        elif sort_by == 'title':
            def sort_key(task):
                return task.title.lower() if task.title else ""
        elif sort_by == 'due_date':
            def sort_key(task):
                return task.due_date or datetime.min  # None dates get earliest value
        elif sort_by == 'created_at':
            def sort_key(task):
                return task.created_at
        elif sort_by == 'status' or sort_by == 'completed':
            def sort_key(task):
                return task.completed  # False (pending) comes before True (completed)
        else:
            # Default to title sorting if invalid sort field
            def sort_key(task):
                return task.title.lower() if task.title else ""

        return sorted(all_tasks, key=sort_key, reverse=not ascending)

    def get_next_id(self) -> int:
        """Get the next available ID (for testing purposes)."""
        return self._next_id