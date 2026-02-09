from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from .priority import PriorityEnum


# Base schema for Todo
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: PriorityEnum = PriorityEnum.medium
    due_date: Optional[datetime] = None


# Schema for creating a Todo
class TodoCreate(TodoBase):
    tag_ids: Optional[List[int]] = []


# Schema for updating a Todo
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[PriorityEnum] = None
    due_date: Optional[datetime] = None
    tag_ids: Optional[List[int]] = None


# Schema for reading a Todo
class TodoRead(TodoBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    # Temporarily leave out the tags field to avoid circular import
    # tags: List['TagRead'] = []


# Schema for reading a Todo with minimal data (for list views)
class TodoReadMinimal(BaseModel):
    id: int
    title: str
    completed: bool
    priority: PriorityEnum
    due_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    user_id: int  # Include user_id as it's needed
    tag_ids: List[int] = []  # Include tag IDs to avoid circular reference
    # Temporarily leave out the tags field to avoid circular import
    # tags: List['TagRead'] = []


# Response model for paginated todos
class TodoPagination(BaseModel):
    todos: List[TodoReadMinimal]
    pagination: dict

# Response model for the GET /todos endpoint
class TodoListResponse(BaseModel):
    success: bool
    data: dict


# For handling circular import
TodoRead.update_forward_refs()