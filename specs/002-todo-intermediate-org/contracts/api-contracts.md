# API Contracts: Todo App - Intermediate Organization & Usability Features

**Feature**: 002-todo-intermediate-org
**Date**: 2025-12-31
**Version**: 1.0

## Overview

This document defines the API contracts for the intermediate-level features (priorities, categories, search, filter, sort) in the Todo application. The contracts specify the interfaces between different architectural layers.

## Domain Layer Contracts

### Task Entity Contract

**Class**: `src.domain.models.Task`

#### Properties
- `id: int` - Immutable unique identifier
- `title: str` - Required task title
- `description: Optional[str]` - Optional task description
- `completed: bool` - Task completion status
- `priority: str` - Priority level, values: "high", "medium", "low" (default: "medium")
- `category: Optional[str]` - Optional category string
- `due_date: Optional[datetime]` - Optional due date
- `created_at: datetime` - Immutable creation timestamp
- `updated_at: datetime` - Last modification timestamp

#### Methods
```python
def mark_complete(self) -> None:
    """Mark task as complete, update updated_at"""

def mark_incomplete(self) -> None:
    """Mark task as incomplete, update updated_at"""

def update(self, title: Optional[str] = None, description: Optional[str] = None,
           priority: Optional[str] = None, category: Optional[str] = None,
           due_date: Optional[datetime] = None) -> None:
    """Update task fields, update updated_at. Validates priority if provided."""
```

#### Validation Rules
- `priority` must be one of: "high", "medium", "low"
- `title` must not be empty
- `due_date` must be valid datetime if provided
- All existing validation rules continue to apply

## Application Layer Contracts

### Repository Interface Contract

**Interface**: `src.application.repositories.TaskRepository`

#### Extended Methods
```python
def search_tasks(self, keyword: str) -> List[Task]:
    """
    Search tasks by keyword in title or description (case-insensitive).
    Returns all matching tasks without modifying original data.
    Returns empty list if no matches found.
    """

def filter_tasks(self, filters: Dict[str, Any]) -> List[Task]:
    """
    Filter tasks by multiple criteria.
    filters keys may include: 'status', 'priority', 'category', 'due_date_before', 'due_date_after'
    Returns tasks matching all specified criteria (AND operation).
    Returns all tasks if no filters specified.
    """

def sort_tasks(self, sort_by: str, ascending: bool = True) -> List[Task]:
    """
    Sort tasks by specified field.
    sort_by values: 'title', 'priority', 'due_date', 'created_at', 'updated_at', 'status'
    Returns new sorted list without modifying original data.
    """
```

#### Inherited Methods (unchanged)
- `get_all_tasks() -> List[Task]`
- `get_task_by_id(task_id: int) -> Optional[Task]`
- `create_task(title: str, description: Optional[str] = None) -> Task`
- `update_task(task_id: int, **updates) -> Optional[Task]`
- `delete_task(task_id: int) -> bool`
- `get_completed_tasks() -> List[Task]`
- `get_pending_tasks() -> List[Task]`

### Service Interface Contract

**Class**: `src.application.services.TodoService`

#### Extended Methods
```python
def search_tasks(self, keyword: str) -> List[Task]:
    """
    Search tasks with validation and error handling.
    Raises ValueError if keyword is empty or invalid.
    Returns list of matching Task objects.
    """

def filter_tasks(self, status: Optional[str] = None, priority: Optional[str] = None,
                category: Optional[str] = None, due_date_before: Optional[datetime] = None,
                due_date_after: Optional[datetime] = None) -> List[Task]:
    """
    Filter tasks with validation for all parameters.
    status values: 'complete', 'incomplete'
    priority values: 'high', 'medium', 'low'
    Returns list of matching Task objects.
    """

def sort_tasks(self, sort_by: str, ascending: bool = True) -> List[Task]:
    """
    Sort tasks with validation for sort field.
    sort_by values: 'title', 'priority', 'due_date', 'created_at', 'updated_at', 'status'
    Raises ValueError for invalid sort field.
    Returns sorted list of Task objects.
    """
```

#### Inherited Methods (unchanged)
- All existing service methods maintain same contracts

## Infrastructure Layer Contracts

### Repository Implementation Contract

**Class**: `src.infrastructure.in_memory_repo.InMemoryTaskRepository`

#### Implementation Guarantees
- All repository interface methods implemented as specified
- Thread-safety: Not thread-safe (single-user application)
- Persistence: In-memory only, data lost on application exit
- Performance: Search/filter/sort operations efficient for <1000 tasks

#### Error Handling
- Invalid inputs raise appropriate Python exceptions
- Repository methods do not handle user input validation (handled at service layer)

## CLI Layer Contracts

### Command Interface Contract

**Class**: `src.cli.commands.TodoCLI`

#### Extended Methods
```python
def search_tasks(self, keyword: str) -> str:
    """
    Execute search operation and return formatted string result.
    Returns user-friendly message including number of matches found.
    Returns error message if search fails.
    """

def filter_tasks(self, **filter_params) -> str:
    """
    Execute filter operation and return formatted string result.
    Returns user-friendly list of matching tasks.
    Returns error message if filter is invalid.
    """

def sort_tasks(self, sort_by: str, ascending: bool = True) -> str:
    """
    Execute sort operation and return formatted string result.
    Returns user-friendly sorted list of tasks.
    Returns error message if sort parameters are invalid.
    """
```

### CLI Argument Contract

**Module**: `src.cli.main`

#### New Command-Line Arguments
- `--priority {high,medium,low}` - Filter by priority level
- `--category TEXT` - Filter by category
- `--search TEXT` - Search keyword
- `--sort-by {title,priority,due_date,created_at,updated_at,status}` - Sort field
- `--descending` - Sort in descending order (default: ascending)
- `--filter-status {complete,incomplete}` - Filter by completion status

#### Backward Compatibility
- All existing command-line arguments continue to work unchanged
- New arguments are optional and do not interfere with existing functionality

## Data Contracts

### Task JSON Representation
```json
{
  "id": 1,
  "title": "Task title",
  "description": "Optional description",
  "completed": false,
  "priority": "medium",
  "category": "Optional category",
  "due_date": "2023-12-31T10:00:00Z",
  "created_at": "2023-01-01T10:00:00Z",
  "updated_at": "2023-01-01T10:00:00Z"
}
```

### Filter Parameters Object
```json
{
  "status": "incomplete",
  "priority": "high",
  "category": "work",
  "due_date_before": "2023-12-31T23:59:59Z",
  "due_date_after": "2023-01-01T00:00:00Z"
}
```

### Sort Parameters Object
```json
{
  "sort_by": "priority",
  "ascending": false
}
```

## Error Contracts

### Error Response Format
```json
{
  "error": "Error message describing the issue",
  "code": "ERROR_CODE",
  "details": {}  // Optional additional error details
}
```

### Common Error Codes
- `INVALID_INPUT`: User provided invalid input
- `TASK_NOT_FOUND`: Requested task does not exist
- `VALIDATION_ERROR`: Data validation failed
- `INTERNAL_ERROR`: Unexpected internal error

## Performance Contracts

### Response Time Guarantees
- Search operations: < 1 second for up to 1000 tasks
- Filter operations: < 1 second for up to 1000 tasks
- Sort operations: < 1 second for up to 1000 tasks
- All existing operations maintain same performance as Basic Level

### Memory Usage
- Additional memory overhead per task: ~50 bytes for new optional fields
- Memory usage remains acceptable for single-user application

## Backward Compatibility Contracts

### Guaranteed Compatibility
- All existing Task objects remain valid
- All existing API methods maintain same signatures
- All existing CLI commands continue to work unchanged
- All existing return formats preserved
- All existing error handling behavior maintained

### New Behavior
- New optional fields have sensible defaults for existing tasks
- New functionality is opt-in only
- No breaking changes to existing functionality