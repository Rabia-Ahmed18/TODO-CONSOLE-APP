"""
Utility functions for date handling, validation, and other common operations
in the Evolutionary Todo Console App.
"""

from datetime import datetime, timedelta
import re


def validate_date_format(date_string: str) -> bool:
    """
    Validates if the given string matches the required date format YYYY-MM-DD HH:MM.

    Args:
        date_string: Date string to validate

    Returns:
        bool: True if format is valid, False otherwise
    """
    if not date_string:
        return False

    # Check if the format matches YYYY-MM-DD HH:MM
    pattern = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$"
    if not re.match(pattern, date_string):
        return False

    try:
        # Try to parse the date to ensure it's a valid date
        datetime.strptime(date_string, "%Y-%m-%d %H:%M")
        return True
    except ValueError:
        return False


def is_date_in_past(date_string: str) -> bool:
    """
    Checks if the given date is in the past compared to current time.

    Args:
        date_string: Date string in format YYYY-MM-DD HH:MM

    Returns:
        bool: True if date is in the past, False otherwise
    """
    if not validate_date_format(date_string):
        return True  # Consider invalid dates as "past" to prevent their use

    date_obj = datetime.strptime(date_string, "%Y-%m-%d %H:%M")
    now = datetime.now()

    return date_obj < now


def add_time_to_date(date_string: str, days: int = 0, weeks: int = 0) -> str:
    """
    Adds days or weeks to a date string and returns the new date string.

    Args:
        date_string: Date string in format YYYY-MM-DD HH:MM
        days: Number of days to add (default 0)
        weeks: Number of weeks to add (default 0)

    Returns:
        str: New date string in format YYYY-MM-DD HH:MM
    """
    if not validate_date_format(date_string):
        raise ValueError("Invalid date format")

    date_obj = datetime.strptime(date_string, "%Y-%m-%d %H:%M")
    new_date = date_obj + timedelta(days=days, weeks=weeks)

    return new_date.strftime("%Y-%m-%d %H:%M")


def format_task_display(task) -> str:
    """
    Formats a task for display in the CLI.

    Args:
        task: Task object to format

    Returns:
        str: Formatted string representation of the task
    """
    status_str = "✓" if task.status else "○"
    due_str = f" | Due: {task.due_date}" if task.due_date else ""
    tags_str = f" | Tags: {', '.join(task.tags)}" if task.tags else ""
    recurring_str = f" | Recurring: {task.recurrence_interval}" if task.is_recurring else ""

    return f"{status_str} [{task.id}] {task.title} | Priority: {task.priority}{due_str}{tags_str}{recurring_str}"
