from typing import List, Optional, Union, Dict
from datetime import datetime
from src.domain.models import Task
from src.domain.validators import validate_task_data
from src.domain.intelligence import TaskGroup
from src.application.repositories import TaskRepository
from src.application.intelligence import IntelligenceService


class TodoService:
    """Main service orchestrating all todo operations."""

    def __init__(self, task_repository: TaskRepository, intelligence_service: IntelligenceService = None):
        """
        Initialize the service with a task repository.

        Args:
            task_repository: Implementation of TaskRepository interface
            intelligence_service: Optional IntelligenceService for intelligent features
        """
        self._task_repository = task_repository
        self._intelligence_service = intelligence_service

    def add_task(self, title: str, description: Optional[str] = None,
                 priority: Optional[str] = None, category: Optional[str] = None,
                 due_date: Optional[datetime] = None) -> Task:
        """
        Add a new task.

        Args:
            title: The title of the task
            description: Optional description of the task
            priority: Optional priority level (high, medium, low)
            category: Optional category
            due_date: Optional due date

        Returns:
            The created task

        Raises:
            ValueError: If task data is invalid
        """
        is_valid, errors = validate_task_data(title, description, priority, category, due_date)
        if not is_valid:
            raise ValueError("; ".join(errors))

        # Create a temporary task to validate
        temp_task = Task(
            id=0,
            title=title,
            description=description,
            completed=False,
            priority=priority or "medium",
            category=category,
            due_date=due_date
        )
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

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                    priority: Optional[str] = None, category: Optional[str] = None,
                    due_date: Optional[datetime] = None) -> Union[Task, None]:
        """
        Update a task.

        Args:
            task_id: The ID of the task to update
            title: Optional new title
            description: Optional new description
            priority: Optional new priority
            category: Optional new category
            due_date: Optional new due date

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
        new_priority = priority if priority is not None else existing_task.priority
        new_category = category if category is not None else existing_task.category
        new_due_date = due_date if due_date is not None else existing_task.due_date

        # Validate the new data
        is_valid, errors = validate_task_data(new_title, new_description, new_priority, new_category, new_due_date)
        if not is_valid:
            raise ValueError("; ".join(errors))

        # Update the task
        updated_task = Task(
            id=existing_task.id,
            title=new_title,
            description=new_description,
            completed=existing_task.completed,
            priority=new_priority,
            category=new_category,
            due_date=new_due_date,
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

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title or description.

        Args:
            keyword: The keyword to search for (case-insensitive)

        Returns:
            List of matching tasks
        """
        if not keyword:
            raise ValueError("Search keyword cannot be empty")

        return self._task_repository.search_tasks(keyword)

    def filter_tasks(self, status: Optional[bool] = None, priority: Optional[str] = None,
                     category: Optional[str] = None, due_date_before: Optional[datetime] = None,
                     due_date_after: Optional[datetime] = None) -> List[Task]:
        """
        Filter tasks by multiple criteria.

        Args:
            status: Filter by completion status (True=completed, False=pending, None=any)
            priority: Filter by priority (high, medium, low)
            category: Filter by category
            due_date_before: Filter tasks with due date before this date
            due_date_after: Filter tasks with due date after this date

        Returns:
            List of tasks matching all filter criteria
        """
        # Validate inputs
        if priority is not None and priority not in ["high", "medium", "low"]:
            raise ValueError(f"Priority must be one of: high, medium, low, got: {priority}")

        if category is not None and not isinstance(category, str):
            raise ValueError(f"Category must be a string, got: {type(category)}")

        # Build filters dictionary
        filters = {}
        if status is not None:
            filters['status'] = status
        if priority is not None:
            filters['priority'] = priority
        if category is not None:
            filters['category'] = category
        if due_date_before is not None:
            filters['due_date_before'] = due_date_before
        if due_date_after is not None:
            filters['due_date_after'] = due_date_after

        return self._task_repository.filter_tasks(filters)

    def sort_tasks(self, sort_by: str, ascending: bool = True) -> List[Task]:
        """
        Sort tasks by specified field.

        Args:
            sort_by: Field to sort by ('title', 'priority', 'due_date', 'created_at', 'status')
            ascending: Sort direction (default: True)

        Returns:
            List of tasks sorted by the specified field
        """
        valid_fields = ['title', 'priority', 'due_date', 'created_at', 'status', 'completed']
        if sort_by not in valid_fields:
            raise ValueError(f"Sort field must be one of: {', '.join(valid_fields)}, got: {sort_by}")

        return self._task_repository.sort_tasks(sort_by, ascending)

    def get_task_suggestions(self) -> List[Task]:
        """
        Get intelligent task suggestions based on historical patterns.

        Returns:
            List of suggested tasks
        """
        if not self._intelligence_service:
            return []
        return self._intelligence_service.suggest_tasks()

    def suggest_task_priority(self, title: str, description: Optional[str] = None) -> str:
        """
        Get priority suggestion for a task based on content analysis.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            Suggested priority level (high, medium, low)
        """
        if not self._intelligence_service:
            return "medium"  # Default priority
        return self._intelligence_service.suggest_priority(title, description)

    def analyze_task_content(self, title: str, description: Optional[str] = None) -> dict:
        """
        Analyze task content for insights.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            Analysis results including urgency score and keywords
        """
        if not self._intelligence_service:
            return {}
        return self._intelligence_service.analyze_task_content(title, description)

    def group_tasks(self, task_ids: List[int] = None) -> List[TaskGroup]:
        """
        Group related tasks together based on similarity.

        Args:
            task_ids: Optional list of task IDs to group (if None, groups all tasks)

        Returns:
            List of TaskGroup objects representing the groups
        """
        if not self._intelligence_service:
            return []
        return self._intelligence_service.group_tasks(task_ids)

    def generate_analytics_report(self) -> dict:
        """
        Generate predictive analytics report based on task history.

        Returns:
            Analytics report with insights and recommendations
        """
        if not self._intelligence_service:
            return {}
        return self._intelligence_service.generate_analytics_report()