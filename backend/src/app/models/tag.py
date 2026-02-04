from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, List, Optional
from datetime import datetime
from pydantic import computed_field
from .base import TodoTagLink

if TYPE_CHECKING:
    from .todo import Todo


class TagBase(SQLModel):
    name: str = Field(min_length=1, max_length=50, unique=True)


class Tag(TagBase, table=True):
    __tablename__ = "tags"

    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to todos through the link table
    # Using lazy loading to avoid circular reference issues
    todos: List["Todo"] = Relationship(back_populates="tags", link_model=TodoTagLink,
                                      sa_relationship_kwargs={"lazy": "select"})