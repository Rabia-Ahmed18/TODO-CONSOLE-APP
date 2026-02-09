# Evolutionary Todo Console App

This is a Python-based, in-memory Todo application that runs in the terminal. The application evolves from basic CRUD to advanced intelligent features using a modular approach.

## Features

- **Full CRUD Operations**: Create, read, update, and delete todo items
- **Priorities**: Assign priority levels (Low, Medium, High) to todo items
- **Tags**: Assign multiple tags to todo items as free-form text
- **Search, Filter, Sort**: Find and organize tasks based on various criteria
- **Due Dates**: Set and track due dates for tasks with validation
- **Reminders**: Receive reminders for tasks due soon
- **Recurring Tasks**: Create tasks that automatically repeat daily or weekly
- **AI Insights**: Get intelligent recommendations based on your task patterns
- **CLI Interface**: Simple command-line interface for easy task management

## Architecture

### Components
- **Models**: Task dataclass definition (`src/models/task.py`)
- **Services**: TodoManager class with all business logic (`src/services/todo_manager.py`)
- **CLI**: Command-line interface (`src/cli/main.py`)
- **Utilities**: Helper functions for date handling, validation, etc. (`src/lib/utils.py`)
- **AI**: Intelligent insights and recommendations (`src/ai/insights.py`)

## Project Structure

```
src/
├── models/
│   └── task.py          # Task dataclass definition
├── services/
│   └── todo_manager.py  # TodoManager class with all business logic
├── cli/
│   └── main.py          # Main CLI loop and command parsing
├── lib/
│   └── utils.py         # Utility functions for date handling, validation, etc.
└── ai/
    └── insights.py      # AI-powered insights and recommendations
```

tests/
├── unit/
│   ├── test_task.py
│   ├── test_todo_manager.py
│   └── test_utils.py

specs/
└── 1-evolutionary-todo-app/
    ├── spec.md
    ├── plan.md
    ├── data-model.md
    ├── research.md
    ├── quickstart.md
    ├── contracts/
    └── tasks.md

docs/
├── README.md
├── API.md
├── architecture.md
├── deployment.md
├── performance.md
├── security.md
├── security-hardening.md
└── validation.md

## Setup Instructions

1. Clone or download the project files
2. Navigate to the project directory
3. Install dependencies:
   ````
   pip install -r requirements.txt
   ````

4. Run the application:
   ````
   python src/cli/main.py
   ````

## Usage

Once the application is running, you can use the following commands:

- `add "Task title"` - Add a new task
- `list` - Display all tasks in a formatted table
- `update <id> "New title"` - Update a task's title
- `delete <id>` - Remove a task by ID
- `done <id>` - Mark a task as completed
- `search "keyword"` - Search tasks by keyword
- `ai-insights` - Get AI-generated insights about your productivity
- `ai-suggest` - Get AI suggestions for task prioritization
- `help` - Show available commands
- `exit` - Quit the application

### Advanced Usage

- Add with priority: `add "Task title" --p High`
- Add with tags: `add "Task title" --t work --t urgent`
- View pending tasks only: `view --filter pending`
- Sort by priority: `view --sort priority`
- Add due date: `add "Task title" --d "2023-12-25 10:00"`
- Add recurring task: `add "Task title" --r Daily`

### Example Workflow

1. Add a task: `add "Buy groceries" --p High --t shopping`
2. View all tasks: `list`
3. Mark as complete: `done 1`
4. Add recurring task: `add "Water plants" --r Daily`
5. Get AI insights: `ai-insights`
6. Exit: `exit`

## Requirements

- Python 3.10 or higher
- tabulate library (for formatted table display)
- pytest (for unit testing)

## Environment Variables

No environment variables required for this console application.

## Running Tests

To run the unit tests:
````
pytest tests/unit/
````"# TODO-WEB-APP" 
"# TODO-WEB-APP" 
"# TODO-WEB-APP" 
