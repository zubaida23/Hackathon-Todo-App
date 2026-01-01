#!/usr/bin/env python3
"""
Todo Application CLI Entry Point

This is the main entry point for the Todo application that can be run directly
with `python main.py` without any installation or virtual environment setup.
"""

import sys
import argparse
from typing import Optional


def interactive_mode(cli) -> int:
    """
    Run the CLI application in interactive mode.

    Args:
        cli: The TodoCLI instance to use for operations

    Returns:
        Exit code (0 for success, non-zero for errors)
    """
    while True:
        print("\n" + "="*40)
        print("         TODO CLI APPLICATION")
        print("="*40)
        print("1. Add task")
        print("2. List tasks")
        print("3. Update task")
        print("4. Delete task")
        print("5. Mark task as complete")
        print("6. Mark task as incomplete")
        print("7. Exit")
        print("="*40)

        try:
            choice = input("Select an option (1-7): ").strip()

            if choice == "1":
                # Add task
                title = input("Enter task title: ").strip()
                if not title:
                    print("Title cannot be empty!")
                    continue
                description = input("Enter task description (optional, press Enter to skip): ").strip()
                if not description:
                    description = None
                result = cli.add_task(title, description)
                print(result)

            elif choice == "2":
                # List tasks
                print("\nFilter options:")
                print("1. All tasks")
                print("2. Completed tasks only")
                print("3. Pending tasks only")
                filter_choice = input("Select filter (1-3, default 1): ").strip()

                if filter_choice == "2":
                    result = cli.list_tasks(completed=True)
                elif filter_choice == "3":
                    result = cli.list_tasks(completed=False)
                else:  # Default to all
                    result = cli.list_tasks()
                print(result)

            elif choice == "3":
                # Update task
                try:
                    task_id = int(input("Enter task ID to update: ").strip())
                except ValueError:
                    print("Invalid task ID! Please enter a number.")
                    continue

                print("Enter new values (press Enter to keep current value):")
                new_title = input("New title (optional): ").strip()
                if not new_title:
                    new_title = None
                new_description = input("New description (optional): ").strip()
                if not new_description:
                    new_description = None

                result = cli.update_task(task_id, new_title, new_description)
                print(result)

            elif choice == "4":
                # Delete task
                try:
                    task_id = int(input("Enter task ID to delete: ").strip())
                except ValueError:
                    print("Invalid task ID! Please enter a number.")
                    continue

                result = cli.delete_task(task_id)
                print(result)

            elif choice == "5":
                # Mark complete
                try:
                    task_id = int(input("Enter task ID to mark complete: ").strip())
                except ValueError:
                    print("Invalid task ID! Please enter a number.")
                    continue

                result = cli.complete_task(task_id)
                print(result)

            elif choice == "6":
                # Mark incomplete
                try:
                    task_id = int(input("Enter task ID to mark incomplete: ").strip())
                except ValueError:
                    print("Invalid task ID! Please enter a number.")
                    continue

                result = cli.incomplete_task(task_id)
                print(result)

            elif choice == "7":
                # Exit
                print("Goodbye!")
                return 0

            else:
                print("Invalid option! Please select a number between 1-7.")

        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            return 0
        except EOFError:
            print("\n\nExiting...")
            return 0
        except Exception as e:
            print(f"An error occurred: {str(e)}")


def main(args: Optional[list] = None) -> int:
    """
    Main entry point for the Todo CLI application.

    Args:
        args: Command-line arguments (for testing, uses sys.argv if None)

    Returns:
        Exit code (0 for success, non-zero for errors)
    """
    # Import here to avoid issues if dependencies are missing
    try:
        from src.application.services import TodoService
        from src.infrastructure.in_memory_repo import InMemoryTaskRepository
        from src.cli.commands import TodoCLI
    except ImportError as e:
        print(f"Error importing required modules: {e}")
        print("Please make sure you're running from the project root directory.")
        return 1

    # Create the application components
    repository = InMemoryTaskRepository()
    service = TodoService(repository)
    cli = TodoCLI(service)

    # Parse arguments
    parser = argparse.ArgumentParser(
        description="A command-line todo application",
        prog="python main.py"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task", nargs='?')
    add_parser.add_argument("--description", "-d", help="Description of the task")

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.add_argument(
        "--status",
        choices=["all", "completed", "pending"],
        default="all",
        help="Filter tasks by completion status"
    )

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("id", type=int, help="ID of the task to update", nargs='?')
    update_parser.add_argument("--title", help="New title for the task")
    update_parser.add_argument("--description", "-d", help="New description for the task")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="ID of the task to delete", nargs='?')

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", type=int, help="ID of the task to mark complete", nargs='?')

    # Incomplete command
    incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
    incomplete_parser.add_argument("id", type=int, help="ID of the task to mark incomplete", nargs='?')

    # Parse arguments
    if args is None:
        if len(sys.argv) == 1:
            # No command-line arguments provided - start interactive mode
            return interactive_mode(cli)
        parsed_args = parser.parse_args()
    else:
        if len(args) == 0:
            # For testing purposes, start interactive mode if no args provided
            return interactive_mode(cli)
        parsed_args = parser.parse_args(args)

    # Execute the appropriate command
    try:
        command = parsed_args.command

        if command == "add":
            if parsed_args.title is None:
                print("Error: Title is required for add command")
                parser.print_help()
                return 1
            result = cli.add_task(parsed_args.title, parsed_args.description)
            print(result)

        elif command == "list":
            if parsed_args.status == "completed":
                result = cli.list_tasks(completed=True)
            elif parsed_args.status == "pending":
                result = cli.list_tasks(completed=False)
            else:  # all
                result = cli.list_tasks()
            print(result)

        elif command == "update":
            if parsed_args.id is None:
                print("Error: ID is required for update command")
                parser.print_help()
                return 1
            result = cli.update_task(
                parsed_args.id,
                parsed_args.title,
                parsed_args.description
            )
            print(result)

        elif command == "delete":
            if parsed_args.id is None:
                print("Error: ID is required for delete command")
                parser.print_help()
                return 1
            result = cli.delete_task(parsed_args.id)
            print(result)

        elif command == "complete":
            if parsed_args.id is None:
                print("Error: ID is required for complete command")
                parser.print_help()
                return 1
            result = cli.complete_task(parsed_args.id)
            print(result)

        elif command == "incomplete":
            if parsed_args.id is None:
                print("Error: ID is required for incomplete command")
                parser.print_help()
                return 1
            result = cli.incomplete_task(parsed_args.id)
            print(result)

        else:
            parser.print_help()
            return 1

        return 0

    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return 0
    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())