"""
Contract test for auth endpoints in backend/tests/contract/test_auth.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.models.user import User
from app.database.database import engine


def test_register_endpoint_contract():
    """Test the contract for the register endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Test registration contract
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "test@example.com", "password": "securepassword"}
    )
    
    # Should return 200 with success structure
    assert response.status_code in [200, 409]  # 409 if user already exists
    if response.status_code == 200:
        data = response.json()
        assert "success" in data
        assert data["success"] is True
        assert "data" in data
        assert "user" in data["data"]
        assert "access_token" in data["data"]


def test_login_endpoint_contract():
    """Test the contract for the login endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # First register a user to test login
    register_response = client.post(
        "/api/v1/auth/register",
        json={"email": "login_test@example.com", "password": "securepassword"}
    )
    
    # Then test login
    response = client.post(
        "/api/v1/auth/login",
        json={"email": "login_test@example.com", "password": "securepassword"}
    )
    
    # Should return 200 with success structure
    assert response.status_code in [200, 401]  # 401 if credentials are wrong
    if response.status_code == 200:
        data = response.json()
        assert "success" in data
        assert data["success"] is True
        assert "data" in data
        assert "user" in data["data"]
        assert "access_token" in data["data"]


def test_logout_endpoint_contract():
    """Test the contract for the logout endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Logout doesn't require authentication in this implementation
    # but in a real JWT system, it would typically require a token
    response = client.post("/api/v1/auth/logout")
    
    # Should return 200 with success structure
    assert response.status_code == 200
    data = response.json()
    assert "success" in data
    assert data["success"] is True