"""
Integration test for todo management flow in backend/tests/integration/test_todo_management.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.models.user import User
from app.models.todo import Todo
from app.database.database import engine


def test_full_todo_lifecycle():
    """Integration test for the complete todo management lifecycle"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "lifecycle_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # CREATE: Create a new todo
    create_response = client.post(
        "/api/v1/todos/",
        json={"title": "Lifecycle test todo", "description": "Test description for lifecycle"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert create_response.status_code == 200
    create_data = create_response.json()
    assert create_data["success"] is True
    todo_id = create_data["data"]["todo"]["id"]
    assert todo_id is not None
    
    # READ: Get the todo list and verify the todo exists
    get_response = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token}"})
    assert get_response.status_code == 200
    get_data = get_response.json()
    assert get_data["success"] is True
    assert len(get_data["data"]["todos"]) >= 1
    
    # Find our specific todo in the list
    todo_found = False
    for todo in get_data["data"]["todos"]:
        if todo["id"] == todo_id:
            assert todo["title"] == "Lifecycle test todo"
            assert todo["description"] == "Test description for lifecycle"
            todo_found = True
            break
    assert todo_found, "Created todo not found in the list"
    
    # UPDATE: Modify the todo
    update_response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "Updated lifecycle test todo", "description": "Updated description"},
        headers={"Authorization": f"Bearer {token}"}
    )
    assert update_response.status_code == 200
    update_data = update_response.json()
    assert update_data["success"] is True
    assert update_data["data"]["todo"]["title"] == "Updated lifecycle test todo"
    assert update_data["data"]["todo"]["description"] == "Updated description"
    
    # VERIFY: Get the todo again to verify the update
    get_updated_response = client.get(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token}"})
    assert get_updated_response.status_code == 200
    get_updated_data = get_updated_response.json()
    assert get_updated_data["success"] is True
    assert get_updated_data["data"]["todo"]["title"] == "Updated lifecycle test todo"
    assert get_updated_data["data"]["todo"]["description"] == "Updated description"
    
    # TOGGLE COMPLETION: Change the completion status
    toggle_response = client.patch(f"/api/v1/todos/{todo_id}/toggle-complete", headers={"Authorization": f"Bearer {token}"})
    assert toggle_response.status_code == 200
    toggle_data = toggle_response.json()
    assert toggle_data["success"] is True
    assert toggle_data["data"]["todo"]["completed"] is True
    
    # VERIFY: Check that the completion status was updated
    get_after_toggle_response = client.get(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token}"})
    assert get_after_toggle_response.status_code == 200
    get_after_toggle_data = get_after_toggle_response.json()
    assert get_after_toggle_data["data"]["todo"]["completed"] is True
    
    # DELETE: Remove the todo
    delete_response = client.delete(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token}"})
    assert delete_response.status_code == 200
    delete_data = delete_response.json()
    assert delete_data["success"] is True
    
    # VERIFY: Check that the todo is gone
    get_deleted_response = client.get(f"/api/v1/todos/{todo_id}", headers={"Authorization": f"Bearer {token}"})
    assert get_deleted_response.status_code == 404


def test_multiple_todos_per_user():
    """Test that a user can have multiple todos"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register and login to get a token
    register_resp = client.post(
        "/api/v1/auth/register",
        json={"email": "multi_todo_test@example.com", "password": "securepassword"}
    )
    assert register_resp.status_code == 200
    token = register_resp.json()["data"]["access_token"]
    
    # Create multiple todos
    todo_titles = ["Todo 1", "Todo 2", "Todo 3"]
    todo_ids = []
    
    for title in todo_titles:
        response = client.post(
            "/api/v1/todos/",
            json={"title": title, "description": f"Description for {title}"},
            headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        todo_ids.append(data["data"]["todo"]["id"])
    
    # Verify all todos exist in the list
    get_response = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token}"})
    assert get_response.status_code == 200
    get_data = get_response.json()
    assert get_data["success"] is True
    
    returned_titles = [todo["title"] for todo in get_data["data"]["todos"]]
    for title in todo_titles:
        assert title in returned_titles


def test_user_data_isolation():
    """Test that users can only access their own todos"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register first user
    register_resp1 = client.post(
        "/api/v1/auth/register",
        json={"email": "user1_isolation_test@example.com", "password": "securepassword"}
    )
    assert register_resp1.status_code == 200
    token1 = register_resp1.json()["data"]["access_token"]
    
    # Register second user
    register_resp2 = client.post(
        "/api/v1/auth/register",
        json={"email": "user2_isolation_test@example.com", "password": "securepassword"}
    )
    assert register_resp2.status_code == 200
    token2 = register_resp2.json()["data"]["access_token"]
    
    # First user creates a todo
    create_resp1 = client.post(
        "/api/v1/todos/",
        json={"title": "User 1's todo", "description": "Only user 1 should see this"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert create_resp1.status_code == 200
    todo_id1 = create_resp1.json()["data"]["todo"]["id"]
    
    # Second user creates a todo
    create_resp2 = client.post(
        "/api/v1/todos/",
        json={"title": "User 2's todo", "description": "Only user 2 should see this"},
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert create_resp2.status_code == 200
    todo_id2 = create_resp2.json()["data"]["todo"]["id"]
    
    # Verify user 1 can only see their own todo
    get_resp1 = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token1}"})
    assert get_resp1.status_code == 200
    data1 = get_resp1.json()
    user1_todo_titles = [todo["title"] for todo in data1["data"]["todos"]]
    assert "User 1's todo" in user1_todo_titles
    assert "User 2's todo" not in user1_todo_titles
    
    # Verify user 2 can only see their own todo
    get_resp2 = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token2}"})
    assert get_resp2.status_code == 200
    data2 = get_resp2.json()
    user2_todo_titles = [todo["title"] for todo in data2["data"]["todos"]]
    assert "User 2's todo" in user2_todo_titles
    assert "User 1's todo" not in user2_todo_titles
    
    # Verify users cannot access each other's specific todos
    get_specific_resp1 = client.get(f"/api/v1/todos/{todo_id2}", headers={"Authorization": f"Bearer {token1}"})
    assert get_specific_resp1.status_code == 404  # User 1 should not be able to access user 2's todo
    
    get_specific_resp2 = client.get(f"/api/v1/todos/{todo_id1}", headers={"Authorization": f"Bearer {token2}"})
    assert get_specific_resp2.status_code == 404  # User 2 should not be able to access user 1's todo