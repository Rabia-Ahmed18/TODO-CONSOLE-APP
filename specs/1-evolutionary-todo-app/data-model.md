# Data Model: Evolutionary Todo Console App

**Feature**: 1-evolutionary-todo-app
**Date**: 2026-01-01

## Entity Definitions

### Task

The Task entity represents a single todo item in the application.

**Attributes**:
- `id`: Integer (auto-incrementing, unique, required)
- `title`: String (task description, required)
- `status`: Boolean (True for completed, False for pending, default: False)
- `priority`: String (enum: "High", "Medium", "Low", default: "Medium")
- `tags`: List of Strings (free-form text tags, default: empty list)
- `due_date`: String (in format "YYYY-MM-DD HH:MM", optional)
- `is_recurring`: Boolean (indicates if task repeats, default: False)
- `recurrence_interval`: String (enum: "Daily", "Weekly", "None", default: "None")

**Validation Rules**:
- `id` must be a positive integer
- `title` must not be empty
- `priority` must be one of "High", "Medium", "Low"
- `due_date` must be in valid "YYYY-MM-DD HH:MM" format if provided
- `recurrence_interval` must be one of "Daily", "Weekly", "None" if `is_recurring` is True

**State Transitions**:
- A task can transition from "Pending" (status=False) to "Completed" (status=True)
- When a recurring task is completed, a new instance is created with updated due date

### TodoManager

The TodoManager entity represents the service that manages the collection of tasks.

**Attributes**:
- `tasks`: List of Task objects (the in-memory storage)
- `next_id`: Integer (tracks the next available ID for auto-increment)

**Methods**:
- `add_task(title, priority, tags, due_date, is_recurring, recurrence_interval)`: Creates and adds a new task
- `get_task(task_id)`: Retrieves a task by ID
- `update_task(task_id, title, priority, tags, due_date)`: Updates an existing task
- `delete_task(task_id)`: Removes a task by ID
- `complete_task(task_id)`: Toggles a task's status to completed
- `list_tasks(filter_status, filter_priority, sort_by)`: Returns filtered and sorted tasks
- `search_tasks(keyword)`: Returns tasks matching the keyword in title or tags
- `get_due_reminders()`: Returns tasks due within 24 hours
- `process_completed_recurring_task(task_id)`: Handles recurrence logic when a task is completed