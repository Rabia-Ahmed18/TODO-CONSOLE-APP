from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, Optional, List
from datetime import datetime
from pydantic import validator

if TYPE_CHECKING:
    from .todo import Todo
    from .user_preferences import UserPreferences


class UserBase(SQLModel):
    email: str = Field(unique=True, nullable=False, max_length=255)


class User(UserBase, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, nullable=False, max_length=255)
    hashed_password: str = Field(nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    is_active: bool = Field(default=True)

    # Relationship to todos owned by this user
    todos: List["Todo"] = Relationship(back_populates="user")

    # Relationship to user preferences - using string reference to avoid circular import
    preferences: "UserPreferences" = Relationship(
        back_populates="user",
        sa_relationship_kwargs={
            "uselist": False
        }
    )

    @validator('email')
    def validate_email(cls, v):
        if '@' not in v:
            raise ValueError('Invalid email address')
        return v


class UserPublic(UserBase):
    id: int
    created_at: datetime
    is_active: bool