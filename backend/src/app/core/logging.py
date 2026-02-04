import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional

# Create logs directory if it doesn't exist
logs_dir = Path("logs")
logs_dir.mkdir(exist_ok=True)

# Define log format
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

def setup_logger(
    name: str, 
    log_file: Optional[str] = None, 
    level: int = logging.INFO
) -> logging.Logger:
    """
    Set up a logger with both file and console handlers.
    
    Args:
        name: Name of the logger
        log_file: Optional file path for logging (if None, uses logs/{name}.log)
        level: Logging level (default: INFO)
    
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler
    if log_file is None:
        log_file = f"logs/{name}.log"
    
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger


# Main application logger
app_logger = setup_logger("todo_app", level=logging.INFO)


def log_operation(operation: str, details: dict = None):
    """
    Log an operation with optional details.
    
    Args:
        operation: Name of the operation being performed
        details: Optional dictionary with additional details
    """
    message = f"Operation: {operation}"
    if details:
        message += f" | Details: {details}"
    
    app_logger.info(message)


def log_error(operation: str, error: Exception, details: dict = None):
    """
    Log an error with context.
    
    Args:
        operation: Name of the operation where error occurred
        error: The exception that occurred
        details: Optional dictionary with additional details
    """
    message = f"Error in '{operation}': {str(error)}"
    if details:
        message += f" | Details: {details}"
    
    app_logger.error(message, exc_info=True)


def log_api_call(endpoint: str, method: str, user_id: Optional[int] = None, 
                 response_time: Optional[float] = None):
    """
    Log API calls with relevant information.
    
    Args:
        endpoint: The API endpoint called
        method: HTTP method used (GET, POST, etc.)
        user_id: ID of the user making the call (if authenticated)
        response_time: Time taken to process the request (in seconds)
    """
    details = {
        "endpoint": endpoint,
        "method": method.upper(),
        "timestamp": datetime.utcnow().isoformat()
    }
    
    if user_id is not None:
        details["user_id"] = user_id
    
    if response_time is not None:
        details["response_time_ms"] = round(response_time * 1000, 2)
    
    log_operation("API_CALL", details)


# Initialize the logger
setup_logger("todo_app")