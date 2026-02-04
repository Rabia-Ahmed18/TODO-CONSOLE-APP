# Deployment

## Overview

The Evolutionary Todo Console App is a standalone Python application that runs locally in the terminal. Since it's a console application with in-memory storage, deployment is simply installing the application on the target system.

## Prerequisites

- Python 3.10+
- pip (Python package installer)

## Installation

### Method 1: Direct Download

1. Download the application files to your local machine
2. Navigate to the application directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Method 2: From Source Repository

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd TODO-CONSOLE-APP
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To start the application:
```bash
python src/cli/main.py
```

## Standalone Executable (Optional)

To create a standalone executable for easier distribution:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Create the executable:
   ```bash
   pyinstaller --onefile src/cli/main.py -n todo-console-app
   ```

3. The executable will be created in the `dist/` directory and can be run without Python installation.

## Environment Variables

The application does not require any environment variables for basic operation.

## Platform Support

The application is cross-platform and runs on:
- Windows
- macOS
- Linux

## Scaling Considerations

- This is a single-user console application with in-memory storage
- Not designed for multi-user scenarios
- For concurrent users, each would need their own instance
- Data is not persisted between sessions unless file-based storage is implemented