"""
Contract test for access control in backend/tests/contract/test_access_control.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.models.user import User
from app.models.todo import Todo
from app.database.database import engine


def test_unauthorized_access_to_protected_endpoints():
    """Test that protected endpoints return 401 without valid authentication"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Try to access protected endpoints without a token
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Unauthorized test", "description": "Should fail without auth"}
    )
    assert create_response.status_code == 401
    
    get_response = client.get("/api/v1/todos/")
    assert get_response.status_code == 401
    
    update_response = client.put(
        "/api/v1/todos/1",
        json={"title": "Updated unauthorized test"}
    )
    assert update_response.status_code == 401
    
    delete_response = client.delete("/api/v1/todos/1")
    assert delete_response.status_code == 401
    
    toggle_response = client.patch("/api/v1/todos/1/toggle-complete")
    assert toggle_response.status_code == 401


def test_invalid_token_handling():
    """Test that endpoints return 401 with invalid/expired tokens"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Try to access protected endpoints with an invalid token
    invalid_headers = {"Authorization": "Bearer invalid.token.here"}
    
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Invalid token test", "description": "Should fail with invalid token"},
        headers=invalid_headers
    )
    assert create_response.status_code == 401
    
    get_response = client.get("/api/v1/todos/", headers=invalid_headers)
    assert get_response.status_code == 401


def test_valid_token_allows_access():
    """Test that valid tokens allow access to protected endpoints"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register and login to get a valid token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "valid_token_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    valid_headers = {"Authorization": f"Bearer {token}"}
    
    # Should be able to access protected endpoints with valid token
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Valid token test", "description": "Should succeed with valid token"},
        headers=valid_headers
    )
    assert create_response.status_code == 200
    
    get_response = client.get("/api/v1/todos/", headers=valid_headers)
    assert get_response.status_code == 200


def test_access_control_contract_structure():
    """Test that access control failures return consistent error structure"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Try to access a protected endpoint without authentication
    response = client.get("/api/v1/todos/")
    
    # Should return 401 with consistent error structure
    assert response.status_code == 401
    data = response.json()
    # The exact structure depends on how the auth is implemented, but should have error details
    assert "detail" in data or "error" in data


def test_user_cannot_access_other_users_data():
    """Test that the API contract enforces user-specific data access"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register first user and create a todo
    register_resp1 = client.post(
        "/api/v1/auth/register",
        json={"email": "owner_user@example.com", "password": "securepassword"}
    )
    assert register_resp1.status_code == 200
    token1 = register_resp1.json()["data"]["access_token"]
    
    create_resp1 = client.post(
        "/api/v1/todos/",
        json={"title": "Owner's todo", "description": "Belongs to owner"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert create_resp1.status_code == 200
    todo_id = create_resp1.json()["data"]["todo"]["id"]
    
    # Register second user
    register_resp2 = client.post(
        "/api/v1/auth/register",
        json={"email": "other_user@example.com", "password": "securepassword"}
    )
    assert register_resp2.status_code == 200
    token2 = register_resp2.json()["data"]["access_token"]
    
    # Second user should not be able to access the first user's todo
    get_resp2 = client.get(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token2}"})
    assert get_resp2.status_code == 404  # Should return 404 instead of 403 to avoid leaking info
    
    # Second user should not be able to update the first user's todo
    update_resp2 = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "Attempted update by other user"},
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert update_resp2.status_code == 404
    
    # Second user should not be able to delete the first user's todo
    delete_resp2 = client.delete(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token2}"})
    assert delete_resp2.status_code == 404
    
    # Second user should not be able to toggle the first user's todo
    toggle_resp2 = client.patch(f"/api/v1/todos/{todo_id}/toggle-complete", headers={"Authorization": f"Bearer {token2}"})
    assert toggle_resp2.status_code == 404