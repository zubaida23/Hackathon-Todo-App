import sys
import argparse
from typing import Optional
from datetime import datetime
from src.application.services import TodoService
from src.infrastructure.in_memory_repo import InMemoryTaskRepository
from src.cli.commands import TodoCLI


def create_argparser():
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        description="A command-line todo application",
        prog="todo"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Title of the task")
    add_parser.add_argument("--description", "-d", help="Description of the task")
    add_parser.add_argument("--priority", choices=["high", "medium", "low"], help="Priority level of the task")
    add_parser.add_argument("--category", help="Category of the task")
    add_parser.add_argument("--due-date", help="Due date of the task (YYYY-MM-DD)")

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
    update_parser.add_argument("id", type=int, help="ID of the task to update")
    update_parser.add_argument("--title", help="New title for the task")
    update_parser.add_argument("--description", "-d", help="New description for the task")
    update_parser.add_argument("--priority", choices=["high", "medium", "low"], help="New priority level for the task")
    update_parser.add_argument("--category", help="New category for the task")
    update_parser.add_argument("--due-date", help="New due date for the task (YYYY-MM-DD)")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="ID of the task to delete")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", type=int, help="ID of the task to mark complete")

    # Incomplete command
    incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
    incomplete_parser.add_argument("id", type=int, help="ID of the task to mark incomplete")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search tasks by keyword")
    search_parser.add_argument("keyword", help="Keyword to search for in task titles or descriptions")

    # Filter command
    filter_parser = subparsers.add_parser("filter", help="Filter tasks by criteria")
    filter_parser.add_argument("--status", choices=["all", "completed", "pending"], help="Filter by completion status")
    filter_parser.add_argument("--priority", choices=["high", "medium", "low"], help="Filter by priority level")
    filter_parser.add_argument("--category", help="Filter by category")
    filter_parser.add_argument("--due-date-before", help="Filter tasks with due date before this date (YYYY-MM-DD)")
    filter_parser.add_argument("--due-date-after", help="Filter tasks with due date after this date (YYYY-MM-DD)")

    # Sort command
    sort_parser = subparsers.add_parser("sort", help="Sort tasks by criteria")
    sort_parser.add_argument("--by", dest="sort_by", choices=["title", "priority", "due_date", "created_at", "status"],
                             default="title", help="Field to sort by")
    sort_parser.add_argument("--order", choices=["asc", "desc"], default="asc",
                             help="Sort order (ascending or descending)")

    return parser


def interactive_mode(cli: TodoCLI) -> int:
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
        print("7. Search tasks")
        print("8. Filter tasks")
        print("9. Sort tasks")
        print("10. Exit")
        print("="*40)

        try:
            choice = input("Select an option (1-10): ").strip()

            if choice == "1":
                # Add task
                title = input("Enter task title: ").strip()
                if not title:
                    print("Title cannot be empty!")
                    continue
                description = input("Enter task description (optional, press Enter to skip): ").strip()
                if not description:
                    description = None
                priority = input("Enter priority (high/medium/low, optional, press Enter to skip): ").strip()
                if not priority:
                    priority = None
                elif priority not in ["high", "medium", "low"]:
                    print("Priority must be one of: high, medium, low")
                    continue
                category = input("Enter category (optional, press Enter to skip): ").strip()
                if not category:
                    category = None
                due_date_str = input("Enter due date (YYYY-MM-DD, optional, press Enter to skip): ").strip()
                if not due_date_str:
                    due_date = None
                else:
                    try:
                        due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
                    except ValueError:
                        print("Invalid date format. Use YYYY-MM-DD.")
                        continue

                result = cli.add_task(title, description, priority, category, due_date)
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
                new_priority = input("New priority (high/medium/low, optional): ").strip()
                if not new_priority:
                    new_priority = None
                elif new_priority not in ["high", "medium", "low"]:
                    print("Priority must be one of: high, medium, low")
                    continue
                new_category = input("New category (optional): ").strip()
                if not new_category:
                    new_category = None
                new_due_date_str = input("New due date (YYYY-MM-DD, optional): ").strip()
                if not new_due_date_str:
                    new_due_date = None
                else:
                    try:
                        new_due_date = datetime.strptime(new_due_date_str, "%Y-%m-%d")
                    except ValueError:
                        print("Invalid date format. Use YYYY-MM-DD.")
                        continue

                result = cli.update_task(task_id, new_title, new_description, new_priority, new_category, new_due_date)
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
                # Search tasks
                keyword = input("Enter keyword to search for: ").strip()
                if not keyword:
                    print("Keyword cannot be empty!")
                    continue
                result = cli.search_tasks(keyword)
                print(result)

            elif choice == "8":
                # Filter tasks
                print("Enter filter criteria (press Enter to skip each):")
                status_input = input("Status (completed/pending, optional): ").strip()
                status = None
                if status_input == "completed":
                    status = True
                elif status_input == "pending":
                    status = False
                elif status_input:
                    print("Status must be 'completed' or 'pending'")
                    continue

                priority_input = input("Priority (high/medium/low, optional): ").strip()
                if priority_input and priority_input not in ["high", "medium", "low"]:
                    print("Priority must be one of: high, medium, low")
                    continue

                category = input("Category (optional): ").strip()
                if not category:
                    category = None

                due_date_before_str = input("Due date before (YYYY-MM-DD, optional): ").strip()
                if due_date_before_str:
                    try:
                        due_date_before = datetime.strptime(due_date_before_str, "%Y-%m-%d")
                    except ValueError:
                        print("Invalid date format. Use YYYY-MM-DD.")
                        continue
                else:
                    due_date_before = None

                due_date_after_str = input("Due date after (YYYY-MM-DD, optional): ").strip()
                if due_date_after_str:
                    try:
                        due_date_after = datetime.strptime(due_date_after_str, "%Y-%m-%d")
                    except ValueError:
                        print("Invalid date format. Use YYYY-MM-DD.")
                        continue
                else:
                    due_date_after = None

                result = cli.filter_tasks(status, priority_input, category, due_date_before, due_date_after)
                print(result)

            elif choice == "9":
                # Sort tasks
                print("Sort options: title, priority, due_date, created_at, status")
                sort_by = input("Sort by (default 'title'): ").strip()
                if not sort_by:
                    sort_by = "title"
                elif sort_by not in ["title", "priority", "due_date", "created_at", "status"]:
                    print("Sort field must be one of: title, priority, due_date, created_at, status")
                    continue

                order_input = input("Order (asc/desc, default 'asc'): ").strip()
                ascending = True
                if order_input == "desc":
                    ascending = False
                elif order_input and order_input != "asc":
                    print("Order must be 'asc' or 'desc'")
                    continue

                result = cli.sort_tasks(sort_by, ascending)
                print(result)

            elif choice == "10":
                # Exit
                print("Goodbye!")
                return 0

            else:
                print("Invalid option! Please select a number between 1-10.")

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
    Run the CLI application.

    Args:
        args: Command-line arguments (for testing, uses sys.argv if None)

    Returns:
        Exit code (0 for success, non-zero for errors)
    """
    # Create the application components
    repository = InMemoryTaskRepository()
    service = TodoService(repository)
    cli = TodoCLI(service)

    # Parse arguments
    parser = create_argparser()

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
            # Parse due date if provided
            due_date = None
            if parsed_args.due_date:
                try:
                    due_date = datetime.strptime(parsed_args.due_date, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.")
                    return 1
            result = cli.add_task(parsed_args.title, parsed_args.description, parsed_args.priority, parsed_args.category, due_date)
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
            # Parse due date if provided
            due_date = None
            if parsed_args.due_date:
                try:
                    due_date = datetime.strptime(parsed_args.due_date, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format. Use YYYY-MM-DD.")
                    return 1
            result = cli.update_task(
                parsed_args.id,
                parsed_args.title,
                parsed_args.description,
                parsed_args.priority,
                parsed_args.category,
                due_date
            )
            print(result)

        elif command == "delete":
            result = cli.delete_task(parsed_args.id)
            print(result)

        elif command == "complete":
            result = cli.complete_task(parsed_args.id)
            print(result)

        elif command == "incomplete":
            result = cli.incomplete_task(parsed_args.id)
            print(result)

        elif command == "search":
            result = cli.search_tasks(parsed_args.keyword)
            print(result)

        elif command == "filter":
            # Parse due dates if provided
            due_date_before = None
            due_date_after = None
            if parsed_args.due_date_before:
                try:
                    due_date_before = datetime.strptime(parsed_args.due_date_before, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format for due_date_before. Use YYYY-MM-DD.")
                    return 1
            if parsed_args.due_date_after:
                try:
                    due_date_after = datetime.strptime(parsed_args.due_date_after, "%Y-%m-%d")
                except ValueError:
                    print("Invalid date format for due_date_after. Use YYYY-MM-DD.")
                    return 1

            # Map status from command line args
            status = None
            if parsed_args.status == "completed":
                status = True
            elif parsed_args.status == "pending":
                status = False

            result = cli.filter_tasks(status, parsed_args.priority, parsed_args.category, due_date_before, due_date_after)
            print(result)

        elif command == "sort":
            ascending = parsed_args.order == "asc"
            result = cli.sort_tasks(parsed_args.sort_by, ascending)
            print(result)

        else:
            parser.print_help()
            return 1

        return 0

    except Exception as e:
        print(f"An error occurred: {str(e)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())