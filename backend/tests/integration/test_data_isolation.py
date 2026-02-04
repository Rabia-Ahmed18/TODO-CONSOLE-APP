"""
Integration test for multi-user data isolation in backend/tests/integration/test_data_isolation.py
"""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.models.user import User
from app.models.todo import Todo
from app.database.database import engine


def test_complete_data_isolation_between_users():
    """Integration test for complete data isolation between different users"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register first user
    user1_email = "isolation_test_user1@example.com"
    register_resp1 = client.post(
        "/api/v1/auth/register",
        json={"email": user1_email, "password": "securepassword1"}
    )
    assert register_resp1.status_code == 200
    token1 = register_resp1.json()["data"]["access_token"]
    
    # Register second user
    user2_email = "isolation_test_user2@example.com"
    register_resp2 = client.post(
        "/api/v1/auth/register",
        json={"email": user2_email, "password": "securepassword2"}
    )
    assert register_resp2.status_code == 200
    token2 = register_resp2.json()["data"]["access_token"]
    
    # User 1 creates multiple todos
    user1_todo_data = [
        {"title": "User 1 Todo 1", "description": "Description for user 1 todo 1"},
        {"title": "User 1 Todo 2", "description": "Description for user 1 todo 2"},
        {"title": "User 1 Todo 3", "description": "Description for user 1 todo 3"}
    ]
    
    user1_todo_ids = []
    for todo_data in user1_todo_data:
        resp = client.post(
            "/api/v1/todos/",
            json=todo_data,
            headers={"Authorization": f"Bearer {token1}"}
        )
        assert resp.status_code == 200
        todo_id = resp.json()["data"]["todo"]["id"]
        user1_todo_ids.append(todo_id)
    
    # User 2 creates multiple todos
    user2_todo_data = [
        {"title": "User 2 Todo 1", "description": "Description for user 2 todo 1"},
        {"title": "User 2 Todo 2", "description": "Description for user 2 todo 2"}
    ]
    
    user2_todo_ids = []
    for todo_data in user2_todo_data:
        resp = client.post(
            "/api/v1/todos/",
            json=todo_data,
            headers={"Authorization": f"Bearer {token2}"}
        )
        assert resp.status_code == 200
        todo_id = resp.json()["data"]["todo"]["id"]
        user2_todo_ids.append(todo_id)
    
    # Verify User 1 can only see their own todos
    get_resp1 = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token1}"})
    assert get_resp1.status_code == 200
    user1_todos = get_resp1.json()["data"]["todos"]
    
    assert len(user1_todos) == len(user1_todo_ids)
    for todo in user1_todos:
        assert todo["id"] in user1_todo_ids
        assert todo["title"] in [td["title"] for td in user1_todo_data]
        assert todo["user_id"] == register_resp1.json()["data"]["user"]["id"]
    
    # Verify User 2 can only see their own todos
    get_resp2 = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token2}"})
    assert get_resp2.status_code == 200
    user2_todos = get_resp2.json()["data"]["todos"]
    
    assert len(user2_todos) == len(user2_todo_ids)
    for todo in user2_todos:
        assert todo["id"] in user2_todo_ids
        assert todo["title"] in [td["title"] for td in user2_todo_data]
        assert todo["user_id"] == register_resp2.json()["data"]["user"]["id"]
    
    # Verify no cross-contamination
    user1_todo_titles = [todo["title"] for todo in user1_todos]
    user2_todo_titles = [todo["title"] for todo in user2_todos]
    
    for title in user1_todo_titles:
        assert title not in user2_todo_titles
    
    for title in user2_todo_titles:
        assert title not in user1_todo_titles


def test_cross_user_access_attempts_fail():
    """Test that attempts to access another user's data fail appropriately"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register two users
    register_resp1 = client.post(
        "/api/v1/auth/register",
        json={"email": "cross_access_test1@example.com", "password": "securepassword1"}
    )
    assert register_resp1.status_code == 200
    token1 = register_resp1.json()["data"]["access_token"]
    
    register_resp2 = client.post(
        "/api/v1/auth/register",
        json={"email": "cross_access_test2@example.com", "password": "securepassword2"}
    )
    assert register_resp2.status_code == 200
    token2 = register_resp2.json()["data"]["access_token"]
    
    # User 1 creates a todo
    create_resp1 = client.post(
        "/api/v1/todos/",
        json={"title": "User 1's private todo", "description": "Should not be accessible to user 2"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert create_resp1.status_code == 200
    private_todo_id = create_resp1.json()["data"]["todo"]["id"]
    
    # User 2 creates a todo
    create_resp2 = client.post(
        "/api/v1/todos/",
        json={"title": "User 2's private todo", "description": "Should not be accessible to user 1"},
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert create_resp2.status_code == 200
    user2_todo_id = create_resp2.json()["data"]["todo"]["id"]
    
    # User 2 tries to access User 1's todo (should fail)
    get_resp_cross = client.get(f"/api/v1/todos/{private_todo_id}", headers={"Authorization": f"Bearer {token2}"})
    assert get_resp_cross.status_code == 404  # Should return 404 to avoid leaking info
    
    # User 2 tries to update User 1's todo (should fail)
    update_resp_cross = client.put(
        f"/api/v1/todos/{private_todo_id}",
        json={"title": "Attempted update by user 2"},
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert update_resp_cross.status_code == 404
    
    # User 2 tries to delete User 1's todo (should fail)
    delete_resp_cross = client.delete(f"/api/v1/todos/{private_todo_id}", headers={"Authorization": f"Bearer {token2}"})
    assert delete_resp_cross.status_code == 404
    
    # User 2 tries to toggle completion of User 1's todo (should fail)
    toggle_resp_cross = client.patch(f"/api/v1/todos/{private_todo_id}/toggle-complete", headers={"Authorization": f"Bearer {token2}"})
    assert toggle_resp_cross.status_code == 404
    
    # Verify User 1's todo still exists and is unchanged
    get_resp_owner = client.get(f"/api/v1/todos/{private_todo_id}", headers={"Authorization": f"Bearer {token1}"})
    assert get_resp_owner.status_code == 200
    todo_data = get_resp_owner.json()["data"]["todo"]
    assert todo_data["title"] == "User 1's private todo"
    assert todo_data["description"] == "Should not be accessible to user 2"


def test_user_cannot_modify_another_users_data_via_list_endpoint():
    """Test that users cannot modify another user's data through the list endpoint"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register two users
    register_resp1 = client.post(
        "/api/v1/auth/register",
        json={"email": "modify_isolation_test1@example.com", "password": "securepassword1"}
    )
    assert register_resp1.status_code == 200
    token1 = register_resp1.json()["data"]["access_token"]
    
    register_resp2 = client.post(
        "/api/v1/auth/register",
        json={"email": "modify_isolation_test2@example.com", "password": "securepassword2"}
    )
    assert register_resp2.status_code == 200
    token2 = register_resp2.json()["data"]["access_token"]
    
    # User 1 creates a todo
    create_resp1 = client.post(
        "/api/v1/todos/",
        json={"title": "User 1's protected todo", "description": "Should be protected"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert create_resp1.status_code == 200
    protected_todo_id = create_resp1.json()["data"]["todo"]["id"]
    
    # Verify User 2 cannot see User 1's todo in their list
    get_resp2 = client.get("/api/v1/todos/", headers={"Authorization": f"Bearer {token2}"})
    assert get_resp2.status_code == 200
    user2_todos = get_resp2.json()["data"]["todos"]
    
    for todo in user2_todos:
        assert todo["id"] != protected_todo_id
        assert todo["title"] != "User 1's protected todo"


def test_data_persistence_with_correct_ownership():
    """Test that todos are correctly associated with their owners in the database"""
    from app.main import app  # Import inside function to avoid circular imports
    client = TestClient(app)
    
    # Register two users
    register_resp1 = client.post(
        "/api/v1/auth/register",
        json={"email": "persistence_test1@example.com", "password": "securepassword1"}
    )
    assert register_resp1.status_code == 200
    user1_id = register_resp1.json()["data"]["user"]["id"]
    token1 = register_resp1.json()["data"]["access_token"]
    
    register_resp2 = client.post(
        "/api/v1/auth/register",
        json={"email": "persistence_test2@example.com", "password": "securepassword2"}
    )
    assert register_resp2.status_code == 200
    user2_id = register_resp2.json()["data"]["user"]["id"]
    token2 = register_resp2.json()["data"]["access_token"]
    
    # Each user creates a todo
    create_resp1 = client.post(
        "/api/v1/todos/",
        json={"title": "User 1's persistent todo", "description": "Owned by user 1"},
        headers={"Authorization": f"Bearer {token1}"}
    )
    assert create_resp1.status_code == 200
    todo1_id = create_resp1.json()["data"]["todo"]["id"]
    
    create_resp2 = client.post(
        "/api/v1/todos/",
        json={"title": "User 2's persistent todo", "description": "Owned by user 2"},
        headers={"Authorization": f"Bearer {token2}"}
    )
    assert create_resp2.status_code == 200
    todo2_id = create_resp2.json()["data"]["todo"]["id"]
    
    # Verify each user can access their own todo and see correct ownership
    get_resp1 = client.get(f"/api/v1/todos/{todo1_id}", headers={"Authorization": f"Bearer {token1}"})
    assert get_resp1.status_code == 200
    retrieved_todo1 = get_resp1.json()["data"]["todo"]
    assert retrieved_todo1["id"] == todo1_id
    assert retrieved_todo1["user_id"] == user1_id
    assert retrieved_todo1["title"] == "User 1's persistent todo"
    
    get_resp2 = client.get(f"/api/v1/todos/{todo2_id}", headers={"Authorization": f"Bearer {token2}"})
    assert get_resp2.status_code == 200
    retrieved_todo2 = get_resp2.json()["data"]["todo"]
    assert retrieved_todo2["id"] == todo2_id
    assert retrieved_todo2["user_id"] == user2_id
    assert retrieved_todo2["title"] == "User 2's persistent todo"