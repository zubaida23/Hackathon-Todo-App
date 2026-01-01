# Todo Application - Task Specifications

## Overview
This document outlines the specific, testable tasks required to implement the Todo application. Each task corresponds to one of the 5 core features and includes acceptance criteria and validation steps.

## Task 1: Implement Task Entity and Validation

### Description
Create the Task data model with all required properties and validation logic.

### Acceptance Criteria
- [x] Task entity has id, title, description, completed status, and timestamps
- [x] Task title validation (1-255 characters, non-empty)
- [x] Task description validation (optional, up to 1000 characters)
- [x] Task has methods to mark complete/incomplete and update properties
- [x] Proper string representations for display

### Validation Steps
1. Create a task with valid data - should succeed
2. Create a task with empty title - should raise ValueError
3. Create a task with title over 255 characters - should raise ValueError
4. Create a task with description over 1000 characters - should raise ValueError
5. Update task properties - should work correctly
6. Mark task as complete/incomplete - should update status and timestamp

## Task 2: Implement In-Memory Repository

### Description
Create the in-memory repository implementation that follows the TaskRepository interface.

### Acceptance Criteria
- [x] Repository interface defined with all required methods
- [x] In-memory implementation using dictionary for O(1) lookup
- [x] Auto-incrementing ID generation starting from 1
- [x] All CRUD operations implemented (add, get, update, delete)
- [x] Get by status filtering implemented

### Validation Steps
1. Add a task - should return task with assigned ID
2. Get task by ID - should return correct task
3. Get all tasks - should return all tasks
4. Update existing task - should update successfully
5. Update non-existent task - should return None
6. Delete existing task - should return True
7. Delete non-existent task - should return False
8. Get tasks by status - should return filtered results

## Task 3: Implement Todo Service

### Description
Create the TodoService that orchestrates business logic and coordinates between entities and repositories.

### Acceptance Criteria
- [x] Service constructor accepts TaskRepository implementation
- [x] All core operations implemented (add, get, update, delete, mark complete/incomplete)
- [x] Proper input validation before operations
- [x] Error handling for invalid operations
- [x] Methods return appropriate responses or None for failures

### Validation Steps
1. Add task with valid data - should return created task
2. Add task with invalid data - should raise ValueError
3. Get all tasks - should return list of all tasks
4. Get task by ID (exists) - should return task
5. Get task by ID (doesn't exist) - should return None
6. Update existing task - should return updated task
7. Update non-existent task - should return None
8. Delete existing task - should return True
9. Delete non-existent task - should return False
10. Mark existing task as complete - should return updated task
11. Mark non-existent task as complete - should return None

## Task 4: Implement Add Task Feature

### Description
Implement the ability to add new tasks through the CLI interface.

### Acceptance Criteria
- [x] CLI command to add tasks with title and optional description
- [x] Proper input validation for task creation
- [x] Success message when task is added
- [x] Error message when task creation fails
- [x] Auto-generated unique IDs for new tasks

### Validation Steps
1. Add task with title only - should succeed with generated ID
2. Add task with title and description - should succeed
3. Add task with empty title - should show error message
4. Add task with title over 255 chars - should show error message
5. Verify new task appears in task list
6. Verify task has correct ID and timestamps

## Task 5: Implement View Tasks Feature

### Description
Implement the ability to view all tasks or filter by completion status.

### Acceptance Criteria
- [x] CLI command to list all tasks
- [x] Option to filter by completion status (all, completed, pending)
- [x] Formatted display of tasks with ID, title, and status
- [x] Detailed display option with full information
- [x] Appropriate message when no tasks exist

### Validation Steps
1. List tasks when no tasks exist - should show appropriate message
2. List tasks when tasks exist - should display all tasks
3. List only completed tasks - should filter correctly
4. List only pending tasks - should filter correctly
5. Verify task display format is readable
6. Verify task completion status is clearly shown

## Task 6: Implement Update Task Feature

### Description
Implement the ability to update existing tasks' title and/or description.

### Acceptance Criteria
- [x] CLI command to update tasks by ID
- [x] Ability to update title only
- [x] Ability to update description only
- [x] Ability to update both title and description
- [x] Error handling for non-existent task IDs
- [x] Success/error messages appropriately displayed

### Validation Steps
1. Update existing task title - should succeed
2. Update existing task description - should succeed
3. Update existing task title and description - should succeed
4. Update non-existent task - should show error message
5. Update with invalid title - should show error message
6. Verify updated task reflects changes in list

## Task 7: Implement Delete Task Feature

### Description
Implement the ability to delete tasks by ID.

### Acceptance Criteria
- [x] CLI command to delete tasks by ID
- [x] Confirmation or clear success message
- [x] Error handling for non-existent task IDs
- [x] Verification that task no longer appears in lists

### Validation Steps
1. Delete existing task - should succeed and show confirmation
2. Delete non-existent task - should show error message
3. Verify deleted task no longer appears in task list
4. Verify other tasks remain unaffected
5. Try to update/delete the deleted task - should fail

## Task 8: Implement Mark Complete/Incomplete Feature

### Description
Implement the ability to toggle task completion status.

### Acceptance Criteria
- [x] CLI command to mark tasks as complete
- [x] CLI command to mark tasks as incomplete
- [x] Error handling for non-existent task IDs
- [x] Update of completion status and timestamp
- [x] Clear feedback on status change

### Validation Steps
1. Mark existing pending task as complete - should succeed
2. Mark existing complete task as complete - should succeed (no change)
3. Mark existing complete task as incomplete - should succeed
4. Mark non-existent task as complete - should show error message
5. Verify status change appears in task list
6. Verify timestamp updates when status changes

## Task 9: Implement CLI Entry Point

### Description
Create the main CLI entry point that handles command parsing and execution.

### Acceptance Criteria
- [x] Main entry point function that processes command-line arguments
- [x] Command routing to appropriate service methods
- [x] Help/usage information display
- [x] Proper exit codes (0 for success, non-zero for errors)
- [x] Error handling for invalid commands or arguments

### Validation Steps
1. Run without arguments - should show help/usage
2. Run with valid add command - should add task
3. Run with valid list command - should list tasks
4. Run with valid update command - should update task
5. Run with valid delete command - should delete task
6. Run with valid complete command - should mark task complete
7. Run with invalid command - should show error and usage
8. Run with insufficient arguments - should show error and usage

## Task 10: Implement Error Handling and Validation

### Description
Implement comprehensive error handling for all invalid inputs and edge cases.

### Acceptance Criteria
- [x] Validation of all user inputs
- [x] Graceful handling of invalid task IDs
- [x] Appropriate error messages for all failure cases
- [x] No crashes on invalid inputs
- [x] Consistent error message format

### Validation Steps
1. Test all commands with invalid task IDs
2. Test all commands with missing required arguments
3. Test all commands with invalid data formats
4. Verify application doesn't crash on invalid inputs
5. Verify error messages are helpful and consistent
6. Test edge cases like empty strings, special characters

## Task 11: Integrate All Components

### Description
Connect all layers together and ensure proper communication between components.

### Acceptance Criteria
- [x] All components work together seamlessly
- [x] Dependency injection properly implemented
- [x] All 5 core features work end-to-end
- [x] No circular dependencies
- [x] Proper separation of concerns maintained

### Validation Steps
1. End-to-end test: Add, view, update, complete, delete tasks
2. Verify data flows correctly between layers
3. Verify business logic is properly separated from UI
4. Test multiple operations in sequence
5. Verify state consistency across operations

## Task 12: Create Setup and Configuration

### Description
Set up the project with proper configuration and dependencies.

### Acceptance Criteria
- [x] pyproject.toml with proper dependencies
- [x] UV configuration for package management
- [x] Proper project structure following clean architecture
- [x] Entry point configured for CLI execution
- [x] Development dependencies for testing

### Validation Steps
1. Install dependencies with UV - should succeed
2. Run the application - should start without errors
3. Verify entry point works correctly
4. Check that all required packages are available
5. Verify project structure matches architecture plan