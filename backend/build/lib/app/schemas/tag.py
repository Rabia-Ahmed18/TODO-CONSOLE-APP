from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


# Base schema for Tag
class TagBase(BaseModel):
    name: str


# Schema for creating a Tag
class TagCreate(TagBase):
    pass


# Schema for updating a Tag
class TagUpdate(BaseModel):
    name: Optional[str] = None


# Schema for reading a Tag
class TagRead(TagBase):
    id: int
    created_at: datetime
    # Leave out the todos field to avoid circular reference