from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """Represents a todo task with core properties and behaviors."""

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = None
    updated_at: datetime = None

    def __post_init__(self):
        """Initialize timestamps if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()

    def mark_complete(self) -> None:
        """Mark the task as complete and update the timestamp."""
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """Mark the task as incomplete and update the timestamp."""
        self.completed = False
        self.updated_at = datetime.now()

    def update(self, title: Optional[str] = None, description: Optional[str] = None) -> None:
        """Update task properties and update the timestamp."""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        self.updated_at = datetime.now()

    def __str__(self) -> str:
        """String representation of the task."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.title}"

    def detailed_str(self) -> str:
        """Detailed string representation of the task."""
        status = "Completed" if self.completed else "Pending"
        desc = f"\n   Description: {self.description}" if self.description else ""
        return f"{self.id}. {self.title}\n   Status: {status}{desc}\n   Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n   Updated: {self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"