# Todo Application - Quick Start Guide

## Prerequisites

### System Requirements
- Python 3.13 or higher
- UV package manager
- Git (for version control)

### Installation Check
Verify your system has the required tools:

```bash
# Check Python version
python --version
# Should show Python 3.13.x or higher

# Check if UV is installed
uv --version
# If not installed, see installation instructions below
```

## Installation

### Installing UV Package Manager
If UV is not installed, choose one of these methods:

#### Option 1: Using pip
```bash
pip install uv
```

#### Option 2: Using curl (recommended)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

#### Option 3: Using Homebrew (macOS)
```bash
brew install uv
```

### Project Setup
1. **Clone or create the project directory:**
   ```bash
   mkdir todo-app
   cd todo-app
   ```

2. **Initialize the project with UV:**
   ```bash
   uv init
   ```

3. **Create the project structure:**
   ```bash
   mkdir -p src/{domain,application,application/use_cases,infrastructure,cli}
   mkdir -p specs/todo
   mkdir -p tests
   ```

4. **Create the initial pyproject.toml:**
   ```bash
   uv add --dev pytest
   ```

## Project Structure
After setup, your project should look like this:

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── domain/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── validators.py
│   ├── application/
│   │   ├── __init__.py
│   │   ├── services.py
│   │   ├── use_cases/
│   │   │   ├── __init__.py
│   │   │   ├── add_task.py
│   │   │   ├── view_tasks.py
│   │   │   ├── update_task.py
│   │   │   ├── delete_task.py
│   │   │   └── mark_task_complete.py
│   │   └── repositories.py
│   ├── infrastructure/
│   │   ├── __init__.py
│   │   └── in_memory_repo.py
│   └── cli/
│       ├── __init__.py
│       ├── main.py
│       └── commands.py
├── specs/
│   └── todo/
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
├── tests/
├── pyproject.toml
└── uv.lock
```

## Configuration

### pyproject.toml
Create or update your `pyproject.toml` file with the following content:

```toml
[project]
name = "todo-app"
version = "0.1.0"
description = "A command-line todo application built with clean architecture"
readme = "README.md"
requires-python = ">=3.13"
dependencies = []

[project.scripts]
todo = "src.cli.main:main"

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-cov>=4.0.0"
]
```

## Running the Application

### Development Mode
To run the application during development:

```bash
# Install the package in development mode
uv sync

# Run the application
uv run python -m src.cli.main
```

### Direct Execution
You can also run the application directly:

```bash
python -m src.cli.main
```

## Basic Usage

Once the application is running, you can use the following commands:

```
todo add "Task title" - Add a new task
todo list - View all tasks
todo update <id> "New title" - Update a task
todo complete <id> - Mark a task as complete
todo delete <id> - Delete a task
todo help - Show available commands
```

## Development Workflow

### Setting up the Development Environment
1. Install dependencies: `uv sync`
2. Activate the virtual environment: `uv venv` (optional)
3. Run tests: `uv run pytest`

### Adding Dependencies
```bash
# Add a new dependency
uv add <package-name>

# Add a dev dependency
uv add --dev <package-name>
```

### Running Tests
```bash
# Run all tests
uv run pytest

# Run tests with coverage
uv run pytest --cov=src
```

## Troubleshooting

### Common Issues

#### Python Version Issues
If you encounter Python version issues:
- Ensure you have Python 3.13+ installed
- Check that your terminal is using the correct Python version
- You can specify the Python version when creating a virtual environment: `uv venv --python 3.13`

#### UV Installation Issues
If UV installation fails:
- Try the curl installation method
- Check your system's PATH environment variable
- Ensure you have appropriate permissions

#### Dependency Conflicts
If you encounter dependency conflicts:
- Run `uv sync --locked` to ensure consistent dependencies
- Update the lock file with `uv lock`

### Getting Help
- Check the project documentation in the `specs/` directory
- Review the architecture plan in `specs/todo/plan.md`
- Examine the data model in `specs/todo/data-model.md`

## Next Steps

1. Review the [Architecture Plan](plan.md) for detailed design decisions
2. Examine the [Data Model](data-model.md) for entity definitions
3. Explore the [Research Document](research.md) for architectural patterns
4. Begin implementation following the [Task Specifications](tasks.md)