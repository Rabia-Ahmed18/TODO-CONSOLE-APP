from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from typing import Union
import traceback
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TodoException(Exception):
    """Base exception class for todo application"""
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class UnauthorizedException(TodoException):
    """Exception raised for unauthorized access"""
    def __init__(self, message: str = "Unauthorized access"):
        super().__init__(message, 401)

class NotFoundException(TodoException):
    """Exception raised when a resource is not found"""
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, 404)

class ValidationException(TodoException):
    """Exception raised for validation errors"""
    def __init__(self, message: str = "Validation error"):
        super().__init__(message, 400)

async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions"""
    logger.error(f"HTTP Exception: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content=jsonable_encoder({
            "success": False,
            "error": {
                "code": f"HTTP_{exc.status_code}",
                "message": str(exc.detail)
            }
        })
    )

async def todo_exception_handler(request: Request, exc: TodoException):
    """Handle custom todo exceptions"""
    logger.error(f"Todo Exception: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": {
                "code": f"TODO_{exc.status_code}",
                "message": exc.message
            }
        }
    )

async def general_exception_handler(request: Request, exc: Exception):
    """Handle general exceptions"""
    logger.error(f"General Exception: {str(exc)}")
    logger.error(traceback.format_exc())
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": {
                "code": "SERVER_ERROR",
                "message": "Internal server error"
            }
        }
    )

def add_exception_handlers(app):
    """Add exception handlers to the FastAPI app"""
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(TodoException, todo_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)