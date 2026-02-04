# Architecture

## Overview

The Evolutionary Todo Console App is a Python-based, in-memory Todo application that runs in the terminal. The application follows a modular architecture with clear separation of concerns between models, services, CLI interface, and utilities.

## Tech Stack

- **Language**: Python 3.10+
- **Core Libraries**: Python Standard Library
- **CLI Framework**: Built-in argparse and shlex modules
- **Data Formatting**: tabulate library for formatted table display
- **Date/Time Handling**: Python's datetime module
- **Testing**: pytest for unit and integration tests

## System Architecture

```
┌─────────────────┐
│   CLI Layer     │  ← User commands and interface
│   (main.py)     │
└─────────────────┘
        │
┌─────────────────┐
│  Service Layer  │  ← Business logic and task management
│ (todo_manager)  │
└─────────────────┘
        │
┌─────────────────┐
│   Model Layer   │  ← Data structures and validation
│    (task.py)    │
└─────────────────┘
        │
┌─────────────────┐
│  Utility Layer  │  ← Helper functions and utilities
│   (utils.py)    │
└─────────────────┘
        │
┌─────────────────┐
│    AI Layer     │  ← AI-powered insights and suggestions
│  (insights.py)  │
└─────────────────┘
```

## Data Flow

1. User enters commands in the CLI
2. CLI parses the command and arguments
3. CLI calls appropriate methods in TodoManager
4. TodoManager processes the business logic
5. TodoManager manipulates Task objects as needed
6. Results are formatted and displayed back to the user

## Key Components

### Models
- `task.py`: Defines the Task dataclass with validation

### Services
- `todo_manager.py`: Contains TodoManager class with all business logic for CRUD operations, filtering, searching, and recurrence handling

### CLI
- `main.py`: Implements the main CLI loop, command parsing, and user interaction

### Utilities
- `utils.py`: Contains helper functions for date validation, formatting, and other common operations

### AI
- `insights.py`: Implements AI-powered analytics, insights, and recommendations based on user task patterns

## In-Memory Storage

The application uses Python lists and dictionaries for in-memory storage as specified in the requirements. All tasks are stored in the TodoManager instance during runtime.

## Security

- Input validation on all user inputs
- Sanitization of command arguments
- Safe handling of date formats and other user-provided data

## Key Design Decisions

- **Modular Architecture**: Clear separation between data models, business logic, and presentation layer
- **In-Memory Storage**: Efficient storage solution for single-user console application
- **Extensibility**: Designed to allow easy addition of new features and commands
- **Maintainability**: Clean code structure with proper abstractions and documentation
- **AI Integration**: Built-in analytics capabilities for productivity insights