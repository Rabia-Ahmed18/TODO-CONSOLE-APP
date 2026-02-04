from sqlmodel import Session, select
from ..models.user import User
from ..schemas.user import UserCreate
from ..core.auth import get_password_hash


def create_user(session: Session, email: str, password: str) -> User:
    """
    Create a new user with the given email and password.
    """
    hashed_password = get_password_hash(password)
    user = User(email=email, hashed_password=hashed_password)
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def get_user_by_email(session: Session, email: str) -> User:
    """
    Get a user by their email address.
    """
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()
    return user


def get_user_by_id(session: Session, user_id: int) -> User:
    """
    Get a user by their ID.
    """
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    return user


def update_user(session: Session, user_id: int, email: str = None, is_active: bool = None) -> User:
    """
    Update a user's information.
    """
    user = get_user_by_id(session, user_id)
    if not user:
        return None

    if email is not None:
        user.email = email
    if is_active is not None:
        user.is_active = is_active

    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def delete_user(session: Session, user_id: int) -> bool:
    """
    Delete a user by their ID.
    """
    user = get_user_by_id(session, user_id)
    if not user:
        return False

    session.delete(user)
    session.commit()
    return True