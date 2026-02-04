from sqlmodel import Session, select
from typing import Optional
from ..models.user_preferences import UserPreferences, UserPreferencesPublic, UserPreferencesBase
from ..models.user import User


def get_user_preferences(session: Session, user_id: int) -> Optional[UserPreferences]:
    """Get user preferences by user ID."""
    statement = select(UserPreferences).where(UserPreferences.user_id == user_id)
    return session.exec(statement).first()


def create_user_preferences(session: Session, user_id: int, preferences_data: UserPreferencesBase) -> UserPreferences:
    """Create user preferences for a user."""
    # Check if preferences already exist
    existing_prefs = get_user_preferences(session, user_id)
    if existing_prefs:
        raise ValueError("User preferences already exist for this user")
    
    # Create new preferences
    user_preferences = UserPreferences(
        user_id=user_id,
        theme=preferences_data.theme,
        animations_enabled=preferences_data.animations_enabled,
        reduced_motion=preferences_data.reduced_motion,
        font_size=preferences_data.font_size,
        high_contrast=preferences_data.high_contrast
    )
    
    session.add(user_preferences)
    session.commit()
    session.refresh(user_preferences)
    
    return user_preferences


def update_user_preferences(session: Session, user_id: int, preferences_data: UserPreferencesBase) -> Optional[UserPreferences]:
    """Update user preferences for a user."""
    user_preferences = get_user_preferences(session, user_id)
    
    if not user_preferences:
        return None
    
    # Update preferences
    user_preferences.theme = preferences_data.theme
    user_preferences.animations_enabled = preferences_data.animations_enabled
    user_preferences.reduced_motion = preferences_data.reduced_motion
    user_preferences.font_size = preferences_data.font_size
    user_preferences.high_contrast = preferences_data.high_contrast
    
    session.add(user_preferences)
    session.commit()
    session.refresh(user_preferences)
    
    return user_preferences


def delete_user_preferences(session: Session, user_id: int) -> bool:
    """Delete user preferences for a user."""
    user_preferences = get_user_preferences(session, user_id)
    
    if not user_preferences:
        return False
    
    session.delete(user_preferences)
    session.commit()
    
    return True