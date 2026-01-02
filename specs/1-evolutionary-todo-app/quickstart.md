# Quickstart Guide: Evolutionary Todo Console App

**Feature**: 1-evolutionary-todo-app
**Date**: 2026-01-01

## Getting Started

This guide will help you set up and start using the Evolutionary Todo Console App.

### Prerequisites

- Python 3.10 or higher
- pip (Python package installer)

### Installation

1. Clone or download the project files
2. Navigate to the project directory
3. Install dependencies (if any):
   ```bash
   pip install -r requirements.txt
   ```
   (Note: For this initial version, there may be no external dependencies beyond Python standard library)

### Running the Application

To start the todo application:

```bash
cd src/cli
python main.py
```

### Basic Usage

Once the application is running, you can use the following commands:

- `add "Task title"` - Add a new task
- `list` - Display all tasks in a formatted table
- `update <id> "New title"` - Update a task's title
- `delete <id>` - Remove a task by ID
- `done <id>` - Mark a task as completed
- `help` - Show available commands
- `exit` - Quit the application

### Advanced Usage

- Add with priority: `add "Task title" --p High`
- Add with tags: `add "Task title" --t work --t urgent`
- View pending tasks only: `view --filter pending`
- Sort by priority: `view --sort priority`
- Search tasks: `search "keyword"`

### Example Workflow

1. Add a task: `add "Buy groceries" --p High --t shopping`
2. View all tasks: `list`
3. Mark as complete: `done 1`
4. Add recurring task: `add "Water plants" --r Daily`
5. Exit: `exit`