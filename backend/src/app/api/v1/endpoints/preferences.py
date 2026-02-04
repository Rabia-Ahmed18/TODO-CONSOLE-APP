from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Optional

from app.database.database import get_session
from app.models.user import User
from app.models.user_preferences import UserPreferences, UserPreferencesPublic, UserPreferencesBase
from app.services.user_preferences_service import get_user_preferences, create_user_preferences, update_user_preferences
from app.core.auth import get_current_active_user

router = APIRouter()


@router.get("/", response_model=UserPreferencesPublic)
def read_user_preferences(
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> UserPreferencesPublic:
    """
    Retrieve the current user's UI/UX preferences.
    """
    preferences = get_user_preferences(session, current_user.id)

    if not preferences:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Preferences not found for user"
        )

    return preferences


@router.post("/", response_model=UserPreferencesPublic)
def create_user_preferences_endpoint(
    preferences_data: UserPreferencesBase,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> UserPreferencesPublic:
    """
    Create UI/UX preferences for the current user.
    """
    try:
        new_preferences = create_user_preferences(session, current_user.id, preferences_data)
        return new_preferences
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.put("/", response_model=UserPreferencesPublic)
def update_user_preferences_endpoint(
    preferences_data: UserPreferencesBase,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
) -> UserPreferencesPublic:
    """
    Update the current user's UI/UX preferences.
    """
    updated_preferences = update_user_preferences(session, current_user.id, preferences_data)

    if not updated_preferences:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Preferences not found for user"
        )

    return updated_preferences