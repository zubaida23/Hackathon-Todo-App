"""
Test backward compatibility of intelligent features with existing basic and intermediate functionality.
"""

import unittest
from datetime import datetime, timedelta
from src.domain.models import Task
from src.domain.intelligence import IntelligenceConfig
from src.application.intelligence import IntelligenceService
from src.application.services import TodoService
from src.infrastructure.in_memory_repo import InMemoryTaskRepository


class TestBackwardCompatibility(unittest.TestCase):
    """Test backward compatibility of intelligent features."""

    def setUp(self):
        self.repo = InMemoryTaskRepository()
        self.config = IntelligenceConfig()
        self.intelligence_service = IntelligenceService(self.repo, self.config)
        self.todo_service = TodoService(self.repo, self.intelligence_service)

    def test_existing_tasks_work_with_intelligence_service(self):
        """Test that existing tasks (without intelligence fields) work with intelligence service."""
        # Create a basic task without intelligence fields
        basic_task = Task(
            id=1,
            title="Basic task",
            description="This is a basic task without intelligence fields",
            priority="medium",
            category="work"
        )
        self.repo.add(basic_task)

        # All basic functionality should still work
        retrieved_task = self.todo_service.get_task_by_id(1)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.title, "Basic task")

        # Intelligence features should handle basic tasks gracefully
        suggestions = self.todo_service.get_task_suggestions()
        self.assertIsInstance(suggestions, list)  # Should not crash

        # Priority suggestion should work
        priority = self.todo_service.suggest_task_priority("New task")
        self.assertIn(priority, ["high", "medium", "low"])

    def test_new_tasks_with_intelligence_fields_work_normally(self):
        """Test that new tasks with intelligence fields work normally."""
        # Add a task using the normal service
        task = self.todo_service.add_task(
            title="Task with intelligence",
            description="This task will have intelligence features",
            priority="high",
            category="personal"
        )

        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Task with intelligence")

        # Retrieve and verify it works with all functionality
        retrieved_task = self.todo_service.get_task_by_id(task.id)
        self.assertIsNotNone(retrieved_task)
        self.assertEqual(retrieved_task.title, "Task with intelligence")

    def test_mixed_tasks_scenarios(self):
        """Test scenarios with both old and new tasks."""
        # Add some basic tasks (simulating existing data)
        basic_task1 = Task(id=1, title="Old task 1", priority="medium")
        basic_task2 = Task(id=2, title="Old task 2", priority="low")
        self.repo.add(basic_task1)
        self.repo.add(basic_task2)

        # Add some new tasks via service
        new_task = self.todo_service.add_task(
            title="New intelligent task",
            priority="high"
        )

        # All tasks should be accessible
        all_tasks = self.todo_service.get_all_tasks()
        self.assertEqual(len(all_tasks), 3)

        # Intelligence features should work with mixed data
        suggestions = self.todo_service.get_task_suggestions()
        self.assertIsInstance(suggestions, list)

        # Analytics should work with mixed data
        analytics = self.todo_service.generate_analytics_report()
        self.assertIsNotNone(analytics)  # Should return a valid report

    def test_basic_functionality_unchanged(self):
        """Test that basic functionality remains unchanged."""
        # Test adding tasks
        task = self.todo_service.add_task("Test task", "Description", "high")
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Test task")

        # Test retrieving tasks
        retrieved = self.todo_service.get_task_by_id(task.id)
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.title, "Test task")

        # Test updating tasks
        updated = self.todo_service.update_task(task.id, title="Updated task")
        self.assertIsNotNone(updated)
        self.assertEqual(updated.title, "Updated task")

        # Test completing tasks
        completed = self.todo_service.mark_task_complete(task.id)
        self.assertIsNotNone(completed)
        self.assertTrue(completed.completed)

        # Test listing tasks
        all_tasks = self.todo_service.get_all_tasks()
        self.assertGreater(len(all_tasks), 0)

        # Test filtering tasks
        completed_tasks = self.todo_service.get_tasks_by_status(True)
        self.assertGreaterEqual(len(completed_tasks), 0)

    def test_intelligence_service_with_empty_repository(self):
        """Test that intelligence service works with empty repository."""
        empty_repo = InMemoryTaskRepository()
        empty_service = IntelligenceService(empty_repo)

        # All intelligence features should handle empty data gracefully
        suggestions = empty_service.suggest_tasks()
        self.assertEqual(suggestions, [])

        groups = empty_service.group_tasks()
        self.assertEqual(groups, [])

        report = empty_service.generate_analytics_report()
        self.assertIsNotNone(report)

    def test_optional_intelligence_features(self):
        """Test that intelligence features are properly optional."""
        # Create todo service without intelligence service
        basic_todo_service = TodoService(self.repo)

        # Basic functionality should still work
        task = basic_todo_service.add_task("Basic task")
        self.assertIsNotNone(task)

        # Intelligence methods should return appropriate defaults
        suggestions = basic_todo_service.get_task_suggestions()
        self.assertEqual(suggestions, [])

        priority = basic_todo_service.suggest_task_priority("Test task")
        self.assertEqual(priority, "medium")  # Default priority

        analytics = basic_todo_service.generate_analytics_report()
        self.assertEqual(analytics, {})  # Empty dict when no intelligence service


if __name__ == '__main__':
    unittest.main()