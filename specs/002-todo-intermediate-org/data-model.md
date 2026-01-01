# Data Model: Todo App - Intermediate Organization & Usability Features

**Feature**: 002-todo-intermediate-org
**Date**: 2025-12-31
**Model Version**: 1.0

## Overview

This document defines the data model extensions for implementing intermediate-level features (priorities, categories, search, filter, sorting) on the existing Todo application. The model extends the existing Task entity while maintaining backward compatibility.

## Entity Extensions

### Task Entity (Extended)

**Current Attributes:**
- `id: int` - Unique identifier (auto-incrementing)
- `title: str` - Task title (required)
- `description: str` - Task description (optional)
- `completed: bool` - Completion status (default: False)
- `created_at: datetime` - Creation timestamp
- `updated_at: datetime` - Last update timestamp

**New Attributes:**
- `priority: str` - Priority level (values: "high", "medium", "low"; default: "medium")
- `category: str` - Category/Tag (optional string, default: None)
- `due_date: datetime` - Due date (optional, default: None)

**Updated Methods:**
- `__init__()` - Constructor updated to accept new optional parameters
- `to_dict()` - Updated to include new attributes
- `from_dict()` - Updated to handle new attributes
- `__str__()` - Updated string representation to include new attributes when present
- `update()` - Updated to handle new attributes

**Validation Rules:**
- `priority` must be one of: "high", "medium", "low"
- `category` must be a valid string if provided
- `due_date` must be a valid datetime if provided
- All existing validation rules remain unchanged

**Backward Compatibility:**
- Existing tasks without new attributes remain valid
- Default values applied when new attributes not specified
- No data migration required

### Filter Entity

**Purpose:** Represents filter criteria for task filtering operations

**Attributes:**
- `status: str` - Completion status filter ("complete", "incomplete", None)
- `priority: str` - Priority filter ("high", "medium", "low", None)
- `category: str` - Category filter (string, None)
- `due_date_before: datetime` - Due date before filter (optional)
- `due_date_after: datetime` - Due date after filter (optional)

**Methods:**
- `matches(task: Task) -> bool` - Check if task matches filter criteria
- `from_params(**kwargs) -> Filter` - Create filter from parameters

**Validation:**
- Priority values must be valid
- Date values must be valid datetimes

### Sort Criteria Entity

**Purpose:** Represents sorting parameters for task sorting operations

**Attributes:**
- `field: str` - Sort field ("title", "priority", "due_date", "created_at", "status")
- `ascending: bool` - Sort direction (default: True)

**Methods:**
- `apply(tasks: List[Task]) -> List[Task]` - Apply sorting to task list
- `get_sort_key(task: Task) -> Any` - Get sort key for a task

**Validation:**
- Field must be one of allowed values
- Ascending must be boolean

## Relationship Model

### Task Relationships
- **Self-contained**: Each Task is independent with all necessary attributes
- **No foreign keys**: Maintains in-memory simplicity
- **Optional attributes**: New fields are optional to maintain compatibility

## Data Flow

### Creation Flow
1. User provides task data (title, optional description, priority, category, due_date)
2. Validation occurs at domain layer
3. Task entity created with default values for unspecified optional fields
4. Task stored in repository

### Search Flow
1. User provides search keyword
2. Search operation iterates through all tasks
3. Matching tasks collected (title or description contains keyword)
4. Results returned without modifying original data

### Filter Flow
1. User provides filter criteria
2. Filter object created and validated
3. Filter applied to task collection
4. Matching tasks returned without modifying original data

### Sort Flow
1. User provides sort criteria (field, direction)
2. Sort object created and validated
3. Sort applied to task collection
4. Sorted tasks returned without modifying original data

## Storage Model

### In-Memory Representation
```
tasks: Dict[int, Task] = {
    1: Task(id=1, title="Sample task", description="...", completed=False,
            priority="medium", category="work", due_date=None,
            created_at=datetime, updated_at=datetime),
    2: Task(id=2, title="Another task", ...),
    ...
}
```

### Backward Compatibility
- Existing tasks without new attributes are preserved
- New attributes default to appropriate values
- No migration script needed
- All existing functionality continues to work

## API Contracts

### Repository Interface Extensions

```python
def search_tasks(self, keyword: str) -> List[Task]:
    """Search tasks by keyword in title or description"""
    pass

def filter_tasks(self, filters: Dict[str, Any]) -> List[Task]:
    """Filter tasks by multiple criteria"""
    pass

def sort_tasks(self, sort_by: str, ascending: bool = True) -> List[Task]:
    """Sort tasks by specified field"""
    pass
```

### Service Layer Extensions

```python
def search_tasks(self, keyword: str) -> List[Task]:
    """Search tasks with validation and error handling"""
    pass

def filter_tasks(self, **filter_params) -> List[Task]:
    """Filter tasks with validation and error handling"""
    pass

def sort_tasks(self, sort_field: str, ascending: bool = True) -> List[Task]:
    """Sort tasks with validation and error handling"""
    pass
```

## Validation Schema

### Task Validation
```
{
  "type": "object",
  "properties": {
    "id": {"type": "integer"},
    "title": {"type": "string", "minLength": 1},
    "description": {"type": ["string", "null"]},
    "completed": {"type": "boolean"},
    "priority": {
      "type": "string",
      "enum": ["high", "medium", "low"],
      "default": "medium"
    },
    "category": {"type": ["string", "null"]},
    "due_date": {"type": ["string", "null"], "format": "date-time"},
    "created_at": {"type": "string", "format": "date-time"},
    "updated_at": {"type": "string", "format": "date-time"}
  },
  "required": ["id", "title", "completed", "created_at", "updated_at"]
}
```

### Filter Validation
```
{
  "type": "object",
  "properties": {
    "status": {"type": ["string", "null"], "enum": ["complete", "incomplete"]},
    "priority": {"type": ["string", "null"], "enum": ["high", "medium", "low"]},
    "category": {"type": ["string", "null"]},
    "due_date_before": {"type": ["string", "null"], "format": "date-time"},
    "due_date_after": {"type": ["string", "null"], "format": "date-time"}
  }
}
```

## Performance Considerations

### Search Complexity
- Time: O(n) where n is number of tasks
- Space: O(m) where m is number of matching tasks
- Acceptable for up to 1000 tasks

### Filter Complexity
- Time: O(n) where n is number of tasks
- Space: O(m) where m is number of matching tasks
- Efficient for expected dataset sizes

### Sort Complexity
- Time: O(n log n) using Python's Timsort
- Space: O(n) for sorted result
- Efficient implementation

## Error Handling Model

### Validation Errors
- Invalid priority values → ValueError with descriptive message
- Invalid datetime formats → ValueError with descriptive message
- Missing required fields → ValidationError

### Business Logic Errors
- Invalid sort fields → ValueError
- Invalid filter combinations → ValueError
- Empty search results → Return empty list (not error)

## Backward Compatibility Guarantees

1. **Existing Tasks**: Tasks created before feature addition remain fully functional
2. **Existing APIs**: All existing methods continue to work without changes
3. **Data Format**: Storage format remains compatible
4. **CLI Commands**: Existing CLI commands continue to work unchanged
5. **Return Types**: All method signatures maintain compatibility

## Extension Points

### Future Enhancements
- Additional priority levels could be added to enum
- Multiple categories could be supported (future advanced feature)
- Custom fields could be added as metadata
- Advanced search operators could be implemented

## Implementation Notes

### Default Values Strategy
- New attributes use sensible defaults to maintain compatibility
- Optional fields are nullable to distinguish between "not set" and "empty"
- Defaults align with common user expectations

### Type Safety
- All new attributes have proper type hints
- Validation occurs at domain boundary
- Runtime type checking where appropriate

### Memory Efficiency
- Optional attributes use None as default to minimize memory impact
- No unnecessary data duplication
- Efficient data structures for search/filter operations