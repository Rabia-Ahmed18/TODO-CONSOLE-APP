from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import Optional
from datetime import timedelta

from app.database.database import get_session
from app.models.user import User
from app.schemas.user import UserCreate, UserPublic
from app.core import auth
from app.services.user_service import create_user, get_user_by_email

router = APIRouter()

@router.post("/register", response_model=dict)
def register(user_create: UserCreate, session: Session = Depends(get_session)):
    """
    Register a new user.
    """
    # Check if user already exists
    existing_user = get_user_by_email(session, user_create.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Create new user
    user = create_user(session, user_create.email, user_create.password)

    # Create access token
    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return {
        "success": True,
        "data": {
            "user": UserPublic.model_validate(user),
            "access_token": access_token
        }
    }

@router.post("/login", response_model=dict)
def login(user_create: UserCreate, session: Session = Depends(get_session)):
    """
    Login an existing user.
    """
    user = auth.authenticate_user(session, user_create.email, user_create.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=auth.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = auth.create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return {
        "success": True,
        "data": {
            "user": UserPublic.model_validate(user),
            "access_token": access_token
        }
    }

@router.post("/logout")
def logout():
    """
    Logout the current user.
    """
    # In a stateless JWT system, the server doesn't store session information
    # The client should simply discard the token
    return {"success": True, "message": "Successfully logged out"}