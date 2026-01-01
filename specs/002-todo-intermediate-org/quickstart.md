# Quickstart Guide: Todo App - Intermediate Organization & Usability Features

**Feature**: 002-todo-intermediate-org
**Date**: 2025-12-31

## Overview

This guide provides a quick overview of implementing the intermediate-level organization features for the Todo application. The features include task priorities, categories, search, filtering, and sorting capabilities.

## Prerequisites

- Python 3.13+
- Existing Todo application codebase (Basic Level completed)
- Development environment set up with required dependencies
- Understanding of existing architecture (domain, application, CLI layers)

## Implementation Steps

### Step 1: Extend Task Entity (Day 1)

**File**: `src/domain/models.py`

1. Add new optional attributes to the Task class:
   ```python
   priority: str = "medium"  # high, medium, low
   category: Optional[str] = None
   due_date: Optional[datetime] = None
   ```

2. Update the Task constructor to accept new parameters
3. Update validation methods to include new fields
4. Update string representation to include new fields when present

### Step 2: Update Repository Interface (Day 1)

**File**: `src/application/repositories.py`

1. Add new methods to `TaskRepository` interface:
   ```python
   def search_tasks(self, keyword: str) -> List[Task]: ...
   def filter_tasks(self, filters: Dict[str, Any]) -> List[Task]: ...
   def sort_tasks(self, sort_by: str, ascending: bool = True) -> List[Task]: ...
   ```

### Step 3: Implement Application Services (Day 2)

**File**: `src/application/services.py`

1. Update `TodoService` to implement new functionality:
   - Search logic (keyword search in title/description)
   - Filter logic (status, priority, category, due date)
   - Sort logic (title, priority, due date)

2. Add validation for new operations
3. Ensure backward compatibility

### Step 4: Update Repository Implementation (Day 3)

**File**: `src/infrastructure/in_memory_repo.py`

1. Implement concrete methods for search, filter, and sort
2. Use efficient Python built-ins for operations
3. Maintain in-memory storage pattern

### Step 5: Extend CLI Commands (Day 4-5)

**File**: `src/cli/commands.py`

1. Add methods to handle new CLI operations
2. Update existing methods to support new parameters

**File**: `src/cli/main.py`

1. Extend argument parser with new options:
   - `--priority` for priority-based filtering
   - `--category` for category-based filtering
   - `--search` for keyword search
   - `--sort-by` for sorting options
   - `--filter` for combined filtering

2. Update interactive mode with new operations

## Key Implementation Details

### Priority Implementation
- Controlled enum: "high", "medium", "low" (default: "medium")
- Validation ensures only valid values
- Display priority in task listings

### Category Implementation
- Optional string field for task categorization
- Support for single category per task
- Category filtering capability

### Search Implementation
- Keyword search in title and description
- Case-insensitive matching
- Return matching tasks without modifying original data

### Filter Implementation
- Support for multiple filter criteria
- Combine filters logically (AND operation)
- Support for status, priority, category, due date

### Sort Implementation
- Support for sorting by title, priority, due date
- Ascending/descending options
- Stable sort for consistent results

## Testing Quick Start

### Unit Tests
1. Test new Task entity methods
2. Test validation logic for new fields
3. Test search/filter/sort algorithms independently

### Integration Tests
1. Test CLI → Service → Repository flow
2. Test backward compatibility with existing tasks
3. Test performance with various dataset sizes

### Acceptance Tests
1. Verify all scenarios from feature specification
2. Test edge cases and error conditions
3. Confirm existing functionality remains intact

## Common Implementation Patterns

### Optional Field Handling
```python
# Example of handling optional fields while maintaining compatibility
if hasattr(task, 'priority'):
    priority = task.priority
else:
    priority = 'medium'  # default for existing tasks
```

### Validation Pattern
```python
def validate_priority(priority: str) -> None:
    if priority not in ['high', 'medium', 'low']:
        raise ValueError(f"Priority must be high, medium, or low, got: {priority}")
```

### Filter Pattern
```python
def filter_tasks(self, **filter_params) -> List[Task]:
    filtered_tasks = self.tasks.copy()
    if filter_params.get('status'):
        filtered_tasks = [t for t in filtered_tasks if t.completed == (filter_params['status'] == 'complete')]
    # Add more filter conditions...
    return filtered_tasks
```

## Performance Considerations

- Search: O(n) linear scan - acceptable for <1000 tasks
- Filter: O(n) linear scan - efficient for expected dataset sizes
- Sort: O(n log n) using Python's Timsort - optimal performance
- Memory: Minimal overhead for optional fields

## Backward Compatibility Checklist

- [ ] Existing tasks without new fields remain valid
- [ ] All existing CLI commands continue to work unchanged
- [ ] All existing API methods maintain compatibility
- [ ] Default values provided for new fields
- [ ] No data migration required

## Verification Steps

1. **Basic Functionality**: Verify Add, View, Update, Delete, Mark Complete still work
2. **New Features**: Test priority assignment, category assignment
3. **Search**: Verify keyword search in title and description
4. **Filter**: Test filtering by status, priority, category
5. **Sort**: Test sorting by title, priority, due date
6. **Performance**: Verify response times under 1 second for 1000 tasks
7. **Edge Cases**: Test with empty datasets, invalid inputs

## Troubleshooting

### Common Issues
- **Validation Errors**: Ensure all new fields have proper validation
- **Backward Compatibility**: Check that existing tasks work with new code
- **Performance**: Monitor search/filter/sort times with larger datasets
- **CLI Parsing**: Verify new command options don't conflict with existing ones

### Quick Fixes
- If existing functionality breaks: Check default values for new optional fields
- If performance is slow: Review algorithm efficiency in search/filter/sort
- If validation is too strict: Review validation rules against specification
- If CLI is confusing: Simplify command options and improve help text

## Next Steps

After implementing the core functionality:

1. Run comprehensive tests against specification scenarios
2. Performance test with various dataset sizes
3. User acceptance testing for CLI usability
4. Code review for architecture compliance
5. Documentation updates for new features