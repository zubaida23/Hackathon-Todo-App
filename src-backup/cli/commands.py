from typing import Optional
from src.application.services import TodoService


class TodoCLI:
    """Command-line interface for the todo application."""

    def __init__(self, todo_service: TodoService):
        """
        Initialize CLI with a todo service.

        Args:
            todo_service: The service to handle business logic
        """
        self._todo_service = todo_service

    def add_task(self, title: str, description: Optional[str] = None) -> str:
        """
        Add a new task via CLI.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            Success message or error message
        """
        try:
            task = self._todo_service.add_task(title, description)
            return f"Task added successfully with ID: {task.id}"
        except ValueError as e:
            return f"Error adding task: {str(e)}"

    def list_tasks(self, completed: Optional[bool] = None) -> str:
        """
        List tasks via CLI.

        Args:
            completed: Optional filter for completion status

        Returns:
            Formatted string of tasks or error message
        """
        try:
            if completed is None:
                tasks = self._todo_service.get_all_tasks()
            else:
                tasks = self._todo_service.get_tasks_by_status(completed)

            if not tasks:
                return "No tasks found."

            task_list = []
            for task in tasks:
                task_list.append(str(task))

            return "\n".join(task_list)
        except Exception as e:
            return f"Error listing tasks: {str(e)}"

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
        try:
            result = self._todo_service.update_task(task_id, title, description)
            if result is None:
                return f"Error: Task with ID {task_id} not found."
            return f"Task {task_id} updated successfully."
        except ValueError as e:
            return f"Error updating task: {str(e)}"

    def delete_task(self, task_id: int) -> str:
        """
        Delete a task via CLI.

        Args:
            task_id: The ID of the task to delete

        Returns:
            Success message or error message
        """
        try:
            success = self._todo_service.delete_task(task_id)
            if success:
                return f"Task {task_id} deleted successfully."
            else:
                return f"Error: Task with ID {task_id} not found."
        except Exception as e:
            return f"Error deleting task: {str(e)}"

    def complete_task(self, task_id: int) -> str:
        """
        Mark a task as complete via CLI.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            Success message or error message
        """
        try:
            result = self._todo_service.mark_task_complete(task_id)
            if result is None:
                return f"Error: Task with ID {task_id} not found."
            return f"Task {task_id} marked as complete."
        except Exception as e:
            return f"Error marking task as complete: {str(e)}"

    def incomplete_task(self, task_id: int) -> str:
        """
        Mark a task as incomplete via CLI.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            Success message or error message
        """
        try:
            result = self._todo_service.mark_task_incomplete(task_id)
            if result is None:
                return f"Error: Task with ID {task_id} not found."
            return f"Task {task_id} marked as incomplete."
        except Exception as e:
            return f"Error marking task as incomplete: {str(e)}"