"""
Unit tests for user service in backend/tests/unit/test_user_service.py
"""
import pytest
from unittest.mock import Mock, MagicMock
from sqlmodel import Session, select
from app.services.user_service import create_user, get_user_by_email
from app.models.user import User


def test_create_user():
    """Unit test for creating a user"""
    # Mock the session
    mock_session = Mock(spec=Session)
    
    # Call the function
    email = "test@example.com"
    password = "securepassword"
    result = create_user(mock_session, email, password)
    
    # Assertions
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()
    mock_session.refresh.assert_called_once()
    
    # Verify the returned user has the correct properties
    assert result.email == email
    assert hasattr(result, 'hashed_password')  # Password should be hashed


def test_get_user_by_email():
    """Unit test for getting a user by email"""
    # Mock the session and query execution
    mock_session = Mock(spec=Session)
    mock_statement = Mock()
    mock_exec_result = Mock()
    
    # Setup the mock chain
    mock_session.exec.return_value.first.return_value = None  # Initially no user
    
    # Call the function
    email = "nonexistent@example.com"
    result = get_user_by_email(mock_session, email)
    
    # Verify the query was constructed and executed
    mock_session.exec.assert_called_once()
    assert result is None
    
    # Test with an existing user
    mock_user = User(email=email, hashed_password="hashed")
    mock_session.reset_mock()  # Reset the mock
    mock_session.exec.return_value.first.return_value = mock_user
    
    result = get_user_by_email(mock_session, email)
    assert result == mock_user