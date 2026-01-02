from fastapi import APIRouter
from .endpoints import todos, tags


# Create the main API router for v1
api_router = APIRouter()

# Include the todo and tag endpoints
api_router.include_router(todos.router, prefix="/todos", tags=["todos"])
api_router.include_router(tags.router, prefix="/tags", tags=["tags"])