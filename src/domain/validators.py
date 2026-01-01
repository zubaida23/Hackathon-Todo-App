from typing import Optional, Tuple
from datetime import datetime


def validate_task_title(title: str) -> bool:
    """Validate task title requirements."""
    if not title or not isinstance(title, str):
        return False
    if len(title.strip()) == 0:
        return False
    if len(title) > 255:
        return False
    return True


def validate_task_description(description: Optional[str]) -> bool:
    """Validate task description requirements."""
    if description is None:
        return True
    if not isinstance(description, str):
        return False
    if len(description) > 1000:
        return False
    return True


def validate_task_priority(priority: Optional[str]) -> bool:
    """Validate task priority requirements."""
    if priority is None:
        return True
    if not isinstance(priority, str):
        return False
    if priority not in ["high", "medium", "low"]:
        return False
    return True


def validate_task_category(category: Optional[str]) -> bool:
    """Validate task category requirements."""
    if category is None:
        return True
    if not isinstance(category, str):
        return False
    if len(category.strip()) == 0:
        return False
    if len(category) > 50:  # Reasonable limit for category names
        return False
    return True


def validate_task_due_date(due_date: Optional[datetime]) -> bool:
    """Validate task due date requirements."""
    if due_date is None:
        return True
    if not isinstance(due_date, datetime):
        return False
    # Additional validation could be added here if needed
    return True


def validate_task_data(title: str, description: Optional[str] = None,
                      priority: Optional[str] = None, category: Optional[str] = None,
                      due_date: Optional[datetime] = None) -> Tuple[bool, list]:
    """
    Validate all task data and return validation result with error messages.

    Args:
        title: The task title to validate
        description: The task description to validate (optional)
        priority: The task priority to validate (optional)
        category: The task category to validate (optional)
        due_date: The task due date to validate (optional)

    Returns:
        A tuple of (is_valid, list_of_error_messages)
    """
    errors = []

    if not validate_task_title(title):
        errors.append("Title is required and must be 1-255 characters")

    if not validate_task_description(description):
        errors.append("Description must be less than 1000 characters if provided")

    if not validate_task_priority(priority):
        errors.append("Priority must be one of: high, medium, low")

    if not validate_task_category(category):
        errors.append("Category must be 1-50 characters if provided")

    if not validate_task_due_date(due_date):
        errors.append("Due date must be a valid datetime if provided")

    return len(errors) == 0, errors