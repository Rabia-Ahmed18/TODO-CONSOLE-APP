"""
Main CLI loop and command parsing for the Evolutionary Todo Console App.
"""
import sys
import argparse
import shlex
from typing import List
from tabulate import tabulate

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.todo_manager import TodoManager
from models.task import Task
from lib.utils import format_task_display, validate_date_format


def main():
    """
    Main function to run the todo application in a loop.
    """
    print("Welcome to the Evolutionary Todo Console App!")
    print("Type 'help' for available commands or 'exit' to quit.")
    
    # Initialize the todo manager
    todo_manager = TodoManager()
    
    # Check for reminders at startup
    due_reminders = todo_manager.get_due_reminders()
    if due_reminders:
        print("\nREMINDERS - Tasks due soon:")
        for task in due_reminders:
            print(f"  - {task.title} (Due: {task.due_date})")
        print()
    
    # Main application loop
    while True:
        try:
            # Get user input
            user_input = input("> ").strip()

            if not user_input:
                continue

            # Parse the command using shlex to handle quoted strings properly
            try:
                parts = shlex.split(user_input)
            except ValueError as e:
                print(f"Error parsing command: {e}")
                continue

            if not parts:
                continue

            command = parts[0].lower()

            if command == "exit" or command == "quit":
                print("Goodbye!")
                break
            elif command == "add":
                handle_add_command(parts, todo_manager)
            elif command == "list" or command == "view":
                handle_list_command(parts, todo_manager)
            elif command == "update":
                handle_update_command(parts, todo_manager)
            elif command == "delete":
                handle_delete_command(parts, todo_manager)
            elif command == "done":
                handle_complete_command(parts, todo_manager)
            elif command == "search":
                handle_search_command(parts, todo_manager)
            elif command == "help":
                show_help()
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


def show_help():
    """Display help information for available commands."""
    help_table = [
        ["add", "Create a new task", 'add "Gym" --p High'],
        ["list", "View tasks", "list --filter pending"],
        ["done", "Mark task finished", "done 1"],
        ["search", "Find tasks", 'search "milk"'],
        ["delete", "Remove task", "delete 1"],
        ["help", "Display this menu", "help"],
        ["exit", "Close application", "exit"]
    ]

    print("-" * 70)
    print("{:<12} | {:<25} | {}".format("COMMAND", "DESCRIPTION", "EXAMPLE"))
    print("-" * 70)
    for row in help_table:
        print("{:<12} | {:<25} | {}".format(row[0], row[1], row[2]))
    print("-" * 70)


def handle_add_command(parts: List[str], todo_manager: TodoManager):
    """Handle the add command to create a new task."""
    if len(parts) < 2:
        print("Usage: add \"task title\" [--p priority] [--t tag] [--d due_date] [--r recurrence]")
        return

    # Extract the title (everything after 'add' until the first option)
    title_parts = []
    i = 1
    while i < len(parts) and not parts[i].startswith("--"):
        title_parts.append(parts[i])
        i += 1

    if not title_parts:
        print("Please provide a task title")
        return

    # Join the title parts and remove quotes if present
    title = " ".join(title_parts)
    if title.startswith('"') and title.endswith('"'):
        title = title[1:-1]
    elif title.startswith("'") and title.endswith("'"):
        title = title[1:-1]

    # Initialize optional parameters
    priority = "Medium"
    tags = []
    due_date = None
    is_recurring = False
    recurrence_interval = "None"

    # Parse optional parameters
    while i < len(parts):
        option = parts[i]
        if option == "--p" and i + 1 < len(parts):
            priority = parts[i + 1]
            if priority not in ["High", "Medium", "Low"]:
                print("Priority must be High, Medium, or Low")
                return
            i += 2
        elif option == "--t" and i + 1 < len(parts):
            tag = parts[i + 1]
            tags.append(tag)
            i += 2
        elif option == "--d" and i + 1 < len(parts):
            due_date = parts[i + 1]
            if due_date.startswith('"') and due_date.endswith('"'):
                due_date = due_date[1:-1]
            elif due_date.startswith("'") and due_date.endswith("'"):
                due_date = due_date[1:-1]

            if not validate_date_format(due_date):
                print(f"Invalid date format: {due_date}. Use YYYY-MM-DD HH:MM")
                return
            i += 2
        elif option == "--r" and i + 1 < len(parts):
            recurrence_interval = parts[i + 1]
            if recurrence_interval not in ["Daily", "Weekly"]:
                print("Recurrence must be Daily or Weekly")
                return
            is_recurring = True
            i += 2
        else:
            i += 1

    try:
        task = todo_manager.add_task(
            title=title,
            priority=priority,
            tags=tags,
            due_date=due_date,
            is_recurring=is_recurring,
            recurrence_interval=recurrence_interval
        )
        print(f"Task added with ID {task.id}: {task.title}")
    except ValueError as e:
        print(f"Error adding task: {e}")


def handle_list_command(parts: List[str], todo_manager: TodoManager):
    """Handle the list command to display tasks."""
    filter_status = None
    sort_by = None

    i = 1
    while i < len(parts):
        option = parts[i]
        if option == "--filter" and i + 1 < len(parts):
            filter_value = parts[i + 1]
            if filter_value.lower() in ["pending", "incomplete"]:
                filter_status = False
            elif filter_value.lower() == "completed":
                filter_status = True
            else:
                print(f"Invalid filter value: {filter_value}. Use 'pending' or 'completed'.")
                return
            i += 2
        elif option == "--sort" and i + 1 < len(parts):
            sort_value = parts[i + 1]
            if sort_value in ["priority", "date"]:
                sort_by = sort_value
            else:
                print(f"Invalid sort value: {sort_value}. Use 'priority' or 'date'.")
                return
            i += 2
        else:
            i += 1

    tasks = todo_manager.list_tasks(
        filter_status=filter_status,
        sort_by=sort_by
    )

    if not tasks:
        print("No tasks found.")
        return

    # Prepare data for tabulate
    headers = ["ID", "Status", "Title", "Priority", "Due Date", "Tags", "Recurring"]
    table_data = []

    for task in tasks:
        status = "Completed" if task.status else "Pending"
        due_date = task.due_date if task.due_date else ""
        tags = ", ".join(task.tags) if task.tags else ""
        recurring = task.recurrence_interval if task.is_recurring else ""

        table_data.append([
            task.id,
            status,
            task.title,
            task.priority,
            due_date,
            tags,
            recurring
        ])

    print(tabulate(table_data, headers=headers, tablefmt="grid"))


def handle_update_command(parts: List[str], todo_manager: TodoManager):
    """Handle the update command to modify an existing task."""
    if len(parts) < 3:
        print("Usage: update <id> \"new title\" [--p priority] [--t tag] [--d due_date]")
        return
    
    try:
        task_id = int(parts[1])
    except ValueError:
        print("Task ID must be a number")
        return
    
    # Extract the new title
    title_parts = []
    i = 2
    while i < len(parts) and not parts[i].startswith("--"):
        title_parts.append(parts[i])
        i += 1
    
    if not title_parts:
        print("Please provide a new task title")
        return
    
    new_title = " ".join(title_parts)
    if new_title.startswith('"') and new_title.endswith('"'):
        new_title = new_title[1:-1]
    elif new_title.startswith("'") and new_title.endswith("'"):
        new_title = new_title[1:-1]
    
    # Initialize optional parameters
    priority = None
    tags = None
    due_date = None
    
    # Parse optional parameters
    while i < len(parts):
        option = parts[i]
        if option == "--p" and i + 1 < len(parts):
            priority = parts[i + 1]
            if priority not in ["High", "Medium", "Low"]:
                print("Priority must be High, Medium, or Low")
                return
            i += 2
        elif option == "--t" and i + 1 < len(parts):
            tags = [parts[i + 1]]  # For simplicity, only one tag at a time
            i += 2
        elif option == "--d" and i + 1 < len(parts):
            due_date = parts[i + 1]
            if due_date.startswith('"') and due_date.endswith('"'):
                due_date = due_date[1:-1]
            elif due_date.startswith("'") and due_date.endswith("'"):
                due_date = due_date[1:-1]
            
            if not validate_date_format(due_date):
                print(f"Invalid date format: {due_date}. Use YYYY-MM-DD HH:MM")
                return
            i += 2
        else:
            i += 1
    
    success = todo_manager.update_task(
        task_id=task_id,
        title=new_title,
        priority=priority,
        tags=tags,
        due_date=due_date
    )
    
    if success:
        print(f"Task {task_id} updated successfully")
    else:
        print(f"Task with ID {task_id} not found")


def handle_delete_command(parts: List[str], todo_manager: TodoManager):
    """Handle the delete command to remove a task."""
    if len(parts) < 2:
        print("Usage: delete <id>")
        return

    try:
        task_id = int(parts[1])
    except ValueError:
        print("Task ID must be a number")
        return

    success = todo_manager.delete_task(task_id)

    if success:
        print(f"Task {task_id} deleted successfully")
    else:
        print(f"Task with ID {task_id} not found")


def handle_complete_command(parts: List[str], todo_manager: TodoManager):
    """Handle the done/complete command to mark a task as completed."""
    if len(parts) < 2:
        print("Usage: done <id>")
        return
    
    try:
        task_id = int(parts[1])
    except ValueError:
        print("Task ID must be a number")
        return
    
    # Check if the task is recurring before completing it
    task = todo_manager.get_task(task_id)
    if task and task.is_recurring:
        new_task = todo_manager.process_completed_recurring_task(task_id)
        if new_task:
            print(f"Recurring task {task_id} completed. New instance created with ID {new_task.id}")
        else:
            print(f"Task {task_id} marked as completed")
    else:
        success = todo_manager.complete_task(task_id)
        if success:
            print(f"Task {task_id} marked as completed")
        else:
            print(f"Task with ID {task_id} not found")


def handle_search_command(parts: List[str], todo_manager: TodoManager):
    """Handle the search command to find tasks by keyword."""
    if len(parts) < 2:
        print("Usage: search \"keyword\"")
        return

    # Extract the search term (everything after 'search' until the first option)
    term_parts = []
    i = 1
    while i < len(parts) and not parts[i].startswith("--"):
        term_parts.append(parts[i])
        i += 1

    if not term_parts:
        print("Please provide a search term")
        return

    # Join the term parts and remove quotes if present
    keyword = " ".join(term_parts)
    if keyword.startswith('"') and keyword.endswith('"'):
        keyword = keyword[1:-1]
    elif keyword.startswith("'") and keyword.endswith("'"):
        keyword = keyword[1:-1]

    tasks = todo_manager.search_tasks(keyword)

    if not tasks:
        print(f"No tasks found containing '{keyword}'.")
        return

    # Prepare data for tabulate
    headers = ["ID", "Status", "Title", "Priority", "Due Date", "Tags"]
    table_data = []

    for task in tasks:
        status = "Completed" if task.status else "Pending"
        due_date = task.due_date if task.due_date else ""
        tags = ", ".join(task.tags) if task.tags else ""

        table_data.append([
            task.id,
            status,
            task.title,
            task.priority,
            due_date,
            tags
        ])

    print(tabulate(table_data, headers=headers, tablefmt="grid"))


if __name__ == "__main__":
    main()