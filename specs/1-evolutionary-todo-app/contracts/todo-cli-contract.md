# API Contract: Evolutionary Todo Console App

**Feature**: 1-evolutionary-todo-app
**Date**: 2026-01-01

## Overview

This document defines the API contracts for the Evolutionary Todo Console App. Since this is a CLI application, the "API" refers to the command interface and data flow between components.

## Command Interface

### Add Task
- **Command**: `add "Task title" [options]`
- **Options**:
  - `--p <priority>`: Priority level (High, Medium, Low)
  - `--t <tag>`: Tag for the task (can be used multiple times)
  - `--d <date>`: Due date in format "YYYY-MM-DD HH:MM"
  - `--r <interval>`: Recurrence interval (Daily, Weekly)
- **Input**: Task title (required), optional parameters
- **Output**: Success message with assigned task ID
- **Error cases**: Invalid date format, empty title

### List Tasks
- **Command**: `list` or `view [options]`
- **Options**:
  - `--filter <status>`: Filter by status (pending, completed)
  - `--sort <field>`: Sort by field (priority, id)
- **Output**: Formatted table of tasks
- **Error cases**: None

### Update Task
- **Command**: `update <id> "New title" [options]`
- **Options**: Same as add command
- **Input**: Task ID, new title, optional parameters
- **Output**: Success message
- **Error cases**: Invalid task ID, invalid parameters

### Delete Task
- **Command**: `delete <id>`
- **Input**: Task ID
- **Output**: Success message
- **Error cases**: Invalid task ID

### Complete Task
- **Command**: `done <id>` or `complete <id>`
- **Input**: Task ID
- **Output**: Success message
- **Error cases**: Invalid task ID

### Search Tasks
- **Command**: `search <keyword>`
- **Input**: Search keyword
- **Output**: Formatted table of matching tasks
- **Error cases**: None

### Exit
- **Command**: `exit` or `quit`
- **Output**: Application termination
- **Error cases**: None

## Data Contracts

### Task Object
```python
{
    "id": int,           # Unique identifier, auto-incrementing
    "title": str,        # Task description
    "status": bool,      # True for completed, False for pending
    "priority": str,     # "High", "Medium", or "Low"
    "tags": list[str],   # List of tag strings
    "due_date": str,     # Optional, format "YYYY-MM-DD HH:MM"
    "is_recurring": bool,        # Whether task repeats
    "recurrence_interval": str   # "Daily", "Weekly", or "None"
}
```

### Response Object
```python
{
    "status": str,       # "success" or "error"
    "message": str,      # Human-readable message
    "data": dict,        # Optional, contains returned data
    "error_code": str    # Optional, contains error code if status is "error"
}
```