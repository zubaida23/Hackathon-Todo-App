from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List


@dataclass
class Task:
    """Represents a todo task with core properties and behaviors."""

    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: str = "medium"  # high, medium, low
    category: Optional[str] = None
    due_date: Optional[datetime] = None
    created_at: datetime = None
    updated_at: datetime = None

    # Intelligence-related fields
    suggested_by: Optional[str] = None      # Source of suggestion (if task was suggested)
    confidence_score: Optional[float] = None  # Confidence in suggestion (0.0-1.0)
    is_suggested: bool = False              # Whether this task was system-suggested
    parent_group_id: Optional[str] = None   # ID of group this task belongs to
    similarity_score: Optional[float] = None # Score for similarity to other tasks in group
    predicted_completion_probability: Optional[float] = None # Predicted chance of completion
    risk_factors: Optional[List[str]] = None # Factors that might cause delay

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

    def update(self, title: Optional[str] = None, description: Optional[str] = None,
               priority: Optional[str] = None, category: Optional[str] = None,
               due_date: Optional[datetime] = None) -> None:
        """Update task properties and update the timestamp."""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description
        if priority is not None:
            self.priority = priority
        if category is not None:
            self.category = category
        if due_date is not None:
            self.due_date = due_date
        self.updated_at = datetime.now()

    def __str__(self) -> str:
        """String representation of the task."""
        status = "✓" if self.completed else "○"
        priority_indicator = f" [{self.priority.upper()[0]}]" if self.priority else ""
        category_indicator = f" #{self.category}" if self.category else ""
        return f"[{status}]{priority_indicator} {self.id}. {self.title}{category_indicator}"

    def detailed_str(self) -> str:
        """Detailed string representation of the task."""
        status = "Completed" if self.completed else "Pending"
        desc = f"\n   Description: {self.description}" if self.description else ""
        priority_info = f"\n   Priority: {self.priority}" if self.priority else ""
        category_info = f"\n   Category: {self.category}" if self.category else ""
        due_date_info = f"\n   Due: {self.due_date.strftime('%Y-%m-%d %H:%M:%S')}" if self.due_date else ""
        return f"{self.id}. {self.title}\n   Status: {status}{desc}{priority_info}{category_info}{due_date_info}\n   Created: {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}\n   Updated: {self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"