# CLI Command Documentation

This document outlines the CLI commands for the Evolutionary Todo Console App.

## Command Syntax

The application accepts the following commands in the terminal:

### Basic Commands

#### `add "Task title" [options]`
Add a new task to the list.

Options:
- `--p <priority>`: Priority level (High, Medium, Low)
- `--t <tag>`: Tag for the task (can be used multiple times)
- `--d <date>`: Due date in format "YYYY-MM-DD HH:MM"
- `--r <interval>`: Recurrence interval (Daily, Weekly)

Examples:
```
add "Buy groceries"
add "Meeting prep" --p High --t work
add "Doctor appointment" --d "2023-12-25 10:00"
add "Water plants" --r Daily
```

#### `list` or `view [options]`
Display all tasks in a formatted table.

Options:
- `--filter <status>`: Filter by status (pending, completed)
- `--sort <field>`: Sort by field (priority, id)

Examples:
```
list
view --filter pending
list --sort priority
```

#### `update <id> "New title" [options]`
Update an existing task.

Options: Same as add command
- `--p <priority>`: Priority level (High, Medium, Low)
- `--t <tag>`: Tag for the task
- `--d <date>`: Due date in format "YYYY-MM-DD HH:MM"

Examples:
```
update 1 "Updated task title"
update 1 "New title" --p High
```

#### `delete <id>`
Remove a task by ID.

Example:
```
delete 1
```

#### `done <id>` or `complete <id>`
Mark a task as completed.

Example:
```
done 1
complete 2
```

#### `search <keyword>`
Search tasks by keyword in title or tags.

Example:
```
search "groceries"
```

#### `ai-insights`
Generate AI-powered insights about your productivity patterns.

Example:
```
ai-insights
```

#### `ai-suggest`
Get AI suggestions for task prioritization.

Example:
```
ai-suggest
```

#### `help`
Show available commands and their usage.

Example:
```
help
```

#### `exit` or `quit`
Exit the application.

Example:
```
exit
```

## Data Format

### Task Object
```json
{
  "id": int,           // Unique identifier, auto-incrementing
  "title": str,        // Task description
  "status": bool,      // True for completed, False for pending
  "priority": str,     // "High", "Medium", or "Low"
  "tags": list[str],   // List of tag strings
  "due_date": str,     // Optional, format "YYYY-MM-DD HH:MM"
  "is_recurring": bool,        // Whether task repeats
  "recurrence_interval": str   // "Daily", "Weekly", or "None"
}
```

## Error Handling

The application handles the following error conditions:
- Invalid date format: Shows error message and prompts for correct format
- Empty task title: Prevents creation of tasks without titles
- Invalid task ID: Shows error when referencing non-existent tasks
- Invalid priority: Ensures priority is one of "High", "Medium", "Low"
- Invalid recurrence interval: Ensures interval is one of "Daily", "Weekly", "None"