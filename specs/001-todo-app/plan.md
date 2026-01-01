# Todo Application - Architecture Plan

## Overview
This document outlines the architectural plan for the Todo application, a clean, modular, and layered command-line application built with Python 3.13+ following spec-driven development principles.

## Architecture Sketch

### Layered Architecture
```
┌─────────────────┐
│   CLI Layer     │ ← Command-line interface
├─────────────────┤
│  Application    │ ← Business logic and use cases
│     Layer       │
├─────────────────┤
│   Domain Layer  │ ← Task entity and core models
├─────────────────┤
│  Infrastructure │ ← In-memory storage only
│     Layer       │
└─────────────────┘
```

### Components

#### 1. Domain Layer
- **`Task` Entity**: Represents a todo item with id, title, description, and completion status
- **Validation Rules**: Ensures task data integrity and business constraints
- **Value Objects**: Supporting objects that add meaning to the domain

#### 2. Application Layer
- **`TodoService`**: Orchestrates business logic for all core operations
- **Use Cases**:
  - `AddTaskUseCase`: Handles adding new tasks
  - `ViewTasksUseCase`: Handles viewing all tasks
  - `UpdateTaskUseCase`: Handles updating task details
  - `DeleteTaskUseCase`: Handles deleting tasks
  - `MarkTaskCompleteUseCase`: Handles toggling task completion status
- **Repository Interfaces**: Abstract data access contracts

#### 3. Infrastructure Layer
- **`InMemoryTaskRepository`**: Implements repository interfaces using Python data structures
- **Storage Strategy**: Uses dictionary for O(1) task lookup by ID

#### 4. CLI Layer
- **`TodoCLI`**: Main command-line interface
- **Command Handlers**: Processes user commands and delegates to application services
- **Input/Output Management**: Handles user interaction and displays results

## Folder and File Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── models.py        # Task entity
│   │   └── validators.py    # Validation logic
│   ├── application/
│   │   ├── __init__.py
│   │   ├── services.py      # TodoService
│   │   ├── use_cases/       # Use case implementations
│   │   │   ├── __init__.py
│   │   │   ├── add_task.py
│   │   │   ├── view_tasks.py
│   │   │   ├── update_task.py
│   │   │   ├── delete_task.py
│   │   │   └── mark_task_complete.py
│   │   └── repositories.py  # Repository interfaces
│   ├── infrastructure/
│   │   ├── __init__.py
│   │   └── in_memory_repo.py # In-memory repository
│   └── cli/
│       ├── __init__.py
│       ├── main.py          # CLI entry point
│       └── commands.py      # Command handlers
├── specs/
│   └── todo/
│       ├── spec.md
│       ├── plan.md          # This file
│       └── tasks.md
├── tests/
├── pyproject.toml
├── uv.lock
└── README.md
```

## Architectural Decisions

### 1. In-Memory Data Structure Choice
**Decision**: Use a Python dictionary (`dict[int, Task]`) as the primary data structure for task storage.

**Rationale**:
- Provides O(1) lookup time for tasks by ID
- Allows for efficient addition, deletion, and update operations
- Maintains uniqueness of task IDs automatically
- Simpler to implement than a list with search operations

### 2. Task ID Generation Strategy
**Decision**: Use an auto-incrementing integer counter starting from 1.

**Rationale**:
- Simple and deterministic approach
- Guarantees uniqueness within the application session
- Easy to understand and predict for users
- No risk of collisions
- Natural ordering of tasks by creation time

### 3. Separation Between Business Logic and CLI Handling
**Decision**: Implement clean architecture with clear separation of concerns:
- **Domain Layer**: Contains Task entity with validation rules
- **Application Layer**: Contains business logic in TodoService
- **Infrastructure Layer**: Handles data storage (in-memory)
- **CLI Layer**: Handles user interface and input/output

**Rationale**:
- Improves testability by isolating business logic from UI concerns
- Makes the application more maintainable and extensible
- Allows for different interface implementations without changing core logic
- Follows SOLID principles and established architectural patterns

## Development Workflow

### Phase 1: Setup
1. Create project structure
2. Set up UV package management
3. Configure pyproject.toml with dependencies
4. Initialize Git repository

### Phase 2: Core Logic Implementation
1. Implement Domain Layer
   - Create Task model with validation
   - Define domain entities and value objects
2. Implement Application Layer
   - Build TodoService with business logic
   - Create use case handlers for each feature
3. Implement Infrastructure Layer
   - Set up in-memory repository
   - Implement data access patterns

### Phase 3: CLI Integration
1. Create command-line interface
2. Connect CLI to application services
3. Implement user interaction patterns
4. Add error handling and validation

### Phase 4: Validation
1. Manual testing of all 5 core features
2. Validate error handling scenarios
3. Verify graceful handling of invalid inputs
4. Execute acceptance scenarios from specifications

## Testing Strategy
- Manual validation using acceptance scenarios from specifications
- Verify all 5 core features (Add, View, Update, Delete, Mark Complete)
- Validate graceful handling of invalid task IDs and inputs

## Technical Details
- Language: Python 3.13+
- Package manager: UV
- Architecture style: Clean, modular, layered
- Development phases: Setup → Core Logic → CLI Integration → Validation