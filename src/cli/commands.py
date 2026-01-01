from typing import Optional
from datetime import datetime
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

    def add_task(self, title: str, description: Optional[str] = None,
                 priority: Optional[str] = None, category: Optional[str] = None,
                 due_date: Optional[datetime] = None) -> str:
        """
        Add a new task via CLI.

        Args:
            title: The title of the task
            description: Optional description of the task
            priority: Optional priority level (high, medium, low)
            category: Optional category
            due_date: Optional due date

        Returns:
            Success message or error message
        """
        try:
            task = self._todo_service.add_task(title, description, priority, category, due_date)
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

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None,
                    priority: Optional[str] = None, category: Optional[str] = None,
                    due_date: Optional[datetime] = None) -> str:
        """
        Update a task via CLI.

        Args:
            task_id: The ID of the task to update
            title: Optional new title
            description: Optional new description
            priority: Optional new priority
            category: Optional new category
            due_date: Optional new due date

        Returns:
            Success message or error message
        """
        try:
            result = self._todo_service.update_task(task_id, title, description, priority, category, due_date)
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

    def search_tasks(self, keyword: str) -> str:
        """
        Search tasks by keyword via CLI.

        Args:
            keyword: The keyword to search for

        Returns:
            Formatted string of matching tasks or error message
        """
        try:
            tasks = self._todo_service.search_tasks(keyword)
            if not tasks:
                return f"No tasks found matching '{keyword}'."

            task_list = []
            for task in tasks:
                task_list.append(str(task))

            return f"Found {len(tasks)} task(s) matching '{keyword}':\n" + "\n".join(task_list)
        except ValueError as e:
            return f"Error searching tasks: {str(e)}"
        except Exception as e:
            return f"Error searching tasks: {str(e)}"

    def filter_tasks(self, status: Optional[bool] = None, priority: Optional[str] = None,
                     category: Optional[str] = None, due_date_before: Optional[datetime] = None,
                     due_date_after: Optional[datetime] = None) -> str:
        """
        Filter tasks by criteria via CLI.

        Args:
            status: Filter by completion status (True=completed, False=pending, None=any)
            priority: Filter by priority (high, medium, low)
            category: Filter by category
            due_date_before: Filter tasks with due date before this date
            due_date_after: Filter tasks with due date after this date

        Returns:
            Formatted string of filtered tasks or error message
        """
        try:
            tasks = self._todo_service.filter_tasks(status, priority, category, due_date_before, due_date_after)
            if not tasks:
                return "No tasks found matching the filter criteria."

            task_list = []
            for task in tasks:
                task_list.append(str(task))

            return f"Found {len(tasks)} task(s) matching filter criteria:\n" + "\n".join(task_list)
        except ValueError as e:
            return f"Error filtering tasks: {str(e)}"
        except Exception as e:
            return f"Error filtering tasks: {str(e)}"

    def sort_tasks(self, sort_by: str, ascending: bool = True) -> str:
        """
        Sort tasks by specified field via CLI.

        Args:
            sort_by: Field to sort by ('title', 'priority', 'due_date', 'created_at', 'status')
            ascending: Sort direction (default: True)

        Returns:
            Formatted string of sorted tasks or error message
        """
        try:
            tasks = self._todo_service.sort_tasks(sort_by, ascending)
            if not tasks:
                return "No tasks to sort."

            task_list = []
            for task in tasks:
                task_list.append(str(task))

            order = "ascending" if ascending else "descending"
            return f"Tasks sorted by {sort_by} ({order} order):\n" + "\n".join(task_list)
        except ValueError as e:
            return f"Error sorting tasks: {str(e)}"
        except Exception as e:
            return f"Error sorting tasks: {str(e)}"

    def get_task_suggestions(self) -> str:
        """
        Get intelligent task suggestions via CLI.

        Returns:
            Formatted string of suggested tasks or error message
        """
        try:
            suggestions = self._todo_service.get_task_suggestions()
            if not suggestions:
                return "No task suggestions available. Complete more tasks to help the system learn your patterns."

            suggestion_list = []
            for i, task in enumerate(suggestions, 1):
                suggestion_list.append(f"{i}. {task.title} (Confidence: {task.confidence_score:.1%})")

            return f"Task Suggestions:\n" + "\n".join(suggestion_list)
        except Exception as e:
            return f"Error getting task suggestions: {str(e)}"

    def suggest_priority(self, title: str, description: Optional[str] = None) -> str:
        """
        Get priority suggestion for a task via CLI.

        Args:
            title: The title of the task
            description: Optional description of the task

        Returns:
            Suggested priority level or error message
        """
        try:
            suggested_priority = self._todo_service.suggest_task_priority(title, description)
            analysis = self._todo_service.analyze_task_content(title, description)

            result = f"Suggested priority: {suggested_priority.upper()}"
            if analysis.get('urgency_keywords'):
                result += f"\nUrgency keywords found: {', '.join(analysis['urgency_keywords'])}"
            if analysis.get('urgency_score'):
                result += f"\nUrgency score: {analysis['urgency_score']:.2f}"

            return result
        except Exception as e:
            return f"Error suggesting priority: {str(e)}"

    def show_analytics(self) -> str:
        """
        Show analytics report via CLI.

        Returns:
            Analytics report or error message
        """
        try:
            report = self._todo_service.generate_analytics_report()
            if not report:
                return "Analytics features are not available. Enable intelligence features to see insights."

            # Format the report
            output = ["Analytics Report:"]

            # Add metrics if available
            metrics = report.metrics if hasattr(report, 'metrics') else report.get('metrics', {})
            if 'completion_rate' in metrics:
                output.append(f"  Completion Rate: {metrics['completion_rate']:.1%}")
            if 'total_tasks' in metrics:
                output.append(f"  Total Tasks: {metrics['total_tasks']}")
            if 'completed_tasks' in metrics:
                output.append(f"  Completed Tasks: {metrics['completed_tasks']}")
            if 'pending_tasks' in metrics:
                output.append(f"  Pending Tasks: {metrics['pending_tasks']}")

            # Add insights if available
            insights = report.insights if hasattr(report, 'insights') else report.get('insights', [])
            if insights:
                output.append("\nInsights:")
                for insight in insights:
                    output.append(f"  - {insight}")

            # Add recommendations if available
            recommendations = report.recommendations if hasattr(report, 'recommendations') else report.get('recommendations', [])
            if recommendations:
                output.append("\nRecommendations:")
                for recommendation in recommendations:
                    output.append(f"  - {recommendation}")

            return "\n".join(output)
        except Exception as e:
            return f"Error generating analytics report: {str(e)}"