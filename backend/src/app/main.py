from fastapi import FastAPI
from app.api.v1.router import api_router
from app.core.config import settings
from app.database.database import engine
from sqlmodel import SQLModel

# Import all models to register them with SQLModel and resolve circular dependencies
# Import all models at once to ensure SQLModel can resolve relationships
from app.models import priority, tag, base, user, user_preferences, todo

from app.core import error_handlers
from fastapi.middleware.cors import CORSMiddleware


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

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with specific origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include API routes
    app.include_router(api_router, prefix=settings.api_v1_prefix)

    # Add exception handlers
    error_handlers.add_exception_handlers(app)

    @app.on_event("startup")
    def on_startup():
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