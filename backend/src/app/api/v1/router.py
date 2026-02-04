from fastapi import APIRouter
from app.api.v1.endpoints import todos, tags, preferences
from app.api.v1.endpoints import auth
from app.api.v1.endpoints import realtime
from app.api.v1.endpoints import import_export


# Create the main API router for v1
api_router = APIRouter()

# Include the auth endpoints first
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])

# Include the preferences endpoint
api_router.include_router(preferences.router, prefix="/preferences", tags=["preferences"])

# Include the todo and tag endpoints
api_router.include_router(todos.router, prefix="/todos", tags=["todos"])
api_router.include_router(tags.router, prefix="/tags", tags=["tags"])

# Include the realtime endpoints
api_router.include_router(realtime.router, prefix="/realtime", tags=["realtime"])

# Include the import/export endpoints
api_router.include_router(import_export.router, prefix="/import-export", tags=["import-export"])