from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, List, Optional
from datetime import datetime
import enum

if TYPE_CHECKING:
    from .tag import TodoTagLink


# Define the Priority enum
class PriorityEnum(str, enum.Enum):
    low = "Low"
    medium = "Medium"
    high = "High"


# Define the Todo model
class TodoBase(SQLModel):
    title: str = Field(min_length=1, max_length=255)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    priority: PriorityEnum = Field(default=PriorityEnum.medium)
    due_date: Optional[datetime] = Field(default=None)


class Todo(TodoBase, table=True):
    __tablename__ = "todos"

    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})

    # Relationship to tags through the link table
    tags: List["Tag"] = Relationship(back_populates="todos", link_model="TodoTagLink")


# Create the link table for the many-to-many relationship
class TodoTagLink(SQLModel, table=True):
    __tablename__ = "todo_tag_link"
    
    todo_id: int = Field(foreign_key="todos.id", primary_key=True)
    tag_id: int = Field(foreign_key="tags.id", primary_key=True)