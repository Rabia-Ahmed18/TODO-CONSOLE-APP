"""
Integration test for user registration flow in backend/tests/integration/test_user_registration.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.models.user import User
from app.database.database import engine


def test_user_registration_integration():
    """Integration test for the complete user registration flow"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Test registration flow
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "integration_test@example.com", "password": "securepassword123"}
    )
    
    # Verify successful registration
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "data" in data
    assert "user" in data["data"]
    assert "access_token" in data["data"]
    
    user_data = data["data"]["user"]
    assert user_data["email"] == "integration_test@example.com"
    assert "id" in user_data
    assert "created_at" in user_data
    
    # Verify user was actually created in the database
    with Session(engine) as session:
        statement = select(User).where(User.email == "integration_test@example.com")
        user = session.exec(statement).first()
        assert user is not None
        assert user.email == "integration_test@example.com"


def test_duplicate_registration_fails():
    """Test that registering with an existing email fails appropriately"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register a user first
    client.post(
        "/api/v1/auth/register",
        json={"email": "duplicate_test@example.com", "password": "securepassword123"}
    )
    
    # Try to register with the same email again
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "duplicate_test@example.com", "password": "anotherpassword456"}
    )
    
    # Should return 409 Conflict
    assert response.status_code == 409


def test_login_after_registration():
    """Test that a registered user can log in"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register a user
    register_response = client.post(
        "/api/v1/auth/register",
        json={"email": "login_after_reg_test@example.com", "password": "securepassword123"}
    )
    assert register_response.status_code == 200
    
    # Attempt to log in with the same credentials
    login_response = client.post(
        "/api/v1/auth/login",
        json={"email": "login_after_reg_test@example.com", "password": "securepassword123"}
    )
    
    assert login_response.status_code == 200
    login_data = login_response.json()
    assert login_data["success"] is True
    assert "data" in login_data
    assert "access_token" in login_data["data"]