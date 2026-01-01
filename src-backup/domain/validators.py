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


def validate_task_data(title: str, description: Optional[str] = None) -> Tuple[bool, list]:
    """
    Validate all task data and return validation result with error messages.

    Args:
        title: The task title to validate
        description: The task description to validate (optional)

    Returns:
        A tuple of (is_valid, list_of_error_messages)
    """
    errors = []

    if not validate_task_title(title):
        errors.append("Title is required and must be 1-255 characters")

    if not validate_task_description(description):
        errors.append("Description must be less than 1000 characters if provided")

    return len(errors) == 0, errors