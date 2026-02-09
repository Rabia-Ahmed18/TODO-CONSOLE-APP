from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
from enum import Enum


class ThemePreference(str, Enum):
    dark = "dark"
    light = "light"
    system = "system"


class AnimationPreference(str, Enum):
    enabled = "enabled"
    reduced = "reduced"


class FontSize(str, Enum):
    small = "small"
    normal = "normal"
    large = "large"


class UserPreferencesBase(SQLModel):
    user_id: int = Field(foreign_key="users.id", unique=True)
    theme: ThemePreference = Field(default=ThemePreference.dark)
    animations_enabled: bool = Field(default=True)
    reduced_motion: bool = Field(default=False)
    font_size: FontSize = Field(default=FontSize.normal)
    high_contrast: bool = Field(default=False)


class UserPreferences(UserPreferencesBase, table=True):
    __tablename__ = "user_preferences"

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", unique=True)
    theme: ThemePreference = Field(default=ThemePreference.dark)
    animations_enabled: bool = Field(default=True)
    reduced_motion: bool = Field(default=False)
    font_size: FontSize = Field(default=FontSize.normal)
    high_contrast: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})

    # Relationship to the user - using string reference to avoid circular import
    user: "User" = Relationship(back_populates="preferences")


class UserPreferencesPublic(UserPreferencesBase):
    id: int
    created_at: datetime
    updated_at: datetime