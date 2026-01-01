# Todo Application

A command-line todo application built with clean architecture principles in Python.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks or filter by completion status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete

## Installation

This project uses UV for package management. First, ensure you have UV installed:

```bash
# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then install the project:

```bash
uv sync
```

## Usage

```bash
# Add a new task
todo add "Buy groceries" --description "Milk, eggs, bread"

# List all tasks
todo list

# List only completed tasks
todo list --status completed

# List only pending tasks
todo list --status pending

# Update a task
todo update 1 --title "Buy food" --description "Milk, eggs, bread, fruits"

# Mark a task as complete
todo complete 1

# Mark a task as incomplete
todo incomplete 1

# Delete a task
todo delete 1
```

## Architecture

This application follows clean architecture principles with the following layers:

- **Domain Layer**: Contains the Task entity and validation logic
- **Application Layer**: Contains the TodoService business logic
- **Infrastructure Layer**: Contains the in-memory repository implementation
- **CLI Layer**: Contains the command-line interface

## Development

To run the application directly:

```bash
uv run python -m src.cli.main --help
```

## Testing

Run tests with pytest:

```bash
uv run pytest
```