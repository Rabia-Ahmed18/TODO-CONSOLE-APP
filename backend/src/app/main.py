from fastapi import FastAPI
from .api.v1.router import api_router
from .core.config import settings
from .database.database import engine
from sqlmodel import SQLModel
from .models.todo import Todo  # Import models to register them with SQLModel
from .models.tag import Tag
from .models.priority import PriorityEnum


def create_app():
    """
    Create and configure the FastAPI application.
    """
    app = FastAPI(
        title=settings.project_name,
        version=settings.version,
        debug=settings.debug,
        docs_url="/docs",  # Swagger UI
        redoc_url="/redoc",  # ReDoc
    )

    # Include API routes
    app.include_router(settings.api_v1_prefix, router=api_router)

    @app.on_event("startup")
    async def on_startup():
        """
        Initialize the database on startup.
        """
        # Create database tables
        SQLModel.metadata.create_all(engine)

    return app


# Create the main application instance
app = create_app()


@app.get("/")
def read_root():
    """
    Root endpoint for health check.
    """
    return {"message": "Todo API is running", "version": settings.version}