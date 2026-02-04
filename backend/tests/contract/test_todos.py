"""
Contract test for todo endpoints in backend/tests/contract/test_todos.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.models.user import User
from app.models.todo import Todo
from app.database.database import engine


def test_create_todo_endpoint_contract():
    """Test the contract for the create todo endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # First register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "todo_contract_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # Test create todo contract
    response = client.post(
        "/api/v1/todos/",
        json={"title": "Test todo", "description": "Test description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Should return 200 with success structure
    assert response.status_code == 200
    data = response.json()
    assert "success" in data
    assert data["success"] is True
    assert "data" in data
    assert "todo" in data["data"]
    
    todo_data = data["data"]["todo"]
    assert "id" in todo_data
    assert todo_data["title"] == "Test todo"
    assert todo_data["description"] == "Test description"
    assert "user_id" in todo_data


def test_get_todos_endpoint_contract():
    """Test the contract for the get todos endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # First register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "get_todos_contract_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # Create a todo first
    client.post(
        "/api/v1/todos/",
        json={"title": "Get todos test", "description": "Test description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Test get todos contract
    response = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token}"})
    
    # Should return 200 with success structure
    assert response.status_code == 200
    data = response.json()
    assert "success" in data
    assert data["success"] is True
    assert "data" in data
    assert "todos" in data["data"]
    assert "pagination" in data["data"]


def test_update_todo_endpoint_contract():
    """Test the contract for the update todo endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # First register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "update_contract_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # Create a todo first
    create_resp = client.post(
        "/api/v1/todos/",
        json={"title": "Original title", "description": "Original description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_resp.status_code == 200
    todo_id = create_resp.json()["data"]["todo"]["id"]
    
    # Test update todo contract
    response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "Updated title", "description": "Updated description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    
    # Should return 200 with success structure
    assert response.status_code == 200
    data = response.json()
    assert "success" in data
    assert data["success"] is True
    assert "data" in data
    assert "todo" in data["data"]
    
    updated_todo = data["data"]["todo"]
    assert updated_todo["title"] == "Updated title"
    assert updated_todo["description"] == "Updated description"


def test_delete_todo_endpoint_contract():
    """Test the contract for the delete todo endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # First register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "delete_contract_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # Create a todo first
    create_resp = client.post(
        "/api/v1/todos/",
        json={"title": "Delete test todo", "description": "Test description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_resp.status_code == 200
    todo_id = create_resp.json()["data"]["todo"]["id"]
    
    # Test delete todo contract
    response = client.delete(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token}"})
    
    # Should return 200 with success structure
    assert response.status_code == 200
    data = response.json()
    assert "success" in data
    assert data["success"] is True
    assert "message" in data
    assert data["message"] == "Todo deleted successfully"


def test_toggle_todo_completion_endpoint_contract():
    """Test the contract for the toggle todo completion endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # First register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "toggle_contract_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # Create a todo first
    create_resp = client.post(
        "/api/v1/todos/",
        json={"title": "Toggle test todo", "description": "Test description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_resp.status_code == 200
    todo_id = create_resp.json()["data"]["todo"]["id"]
    
    # Test toggle todo completion contract
    response = client.patch(f"/api/v1/todos/{todo_id}/toggle-complete", headers={"Authorization": f"Bearer {token}"})
    
    # Should return 200 with success structure
    assert response.status_code == 200
    data = response.json()
    assert "success" in data
    assert data["success"] is True
    assert "data" in data
    assert "todo" in data["data"]
    
    toggled_todo = data["data"]["todo"]
    assert "id" in toggled_todo
    assert toggled_todo["id"] == todo_id