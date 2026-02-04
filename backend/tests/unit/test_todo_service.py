"""
Unit tests for todo service in backend/tests/unit/test_todo_service.py
"""
import pytest
from unittest.mock import Mock, MagicMock
from sqlmodel import Session
from app.services.todo_service import TodoService
from app.models.todo import Todo


def test_create_todo():
    """Unit test for creating a todo"""
    # Mock the session
    mock_session = Mock(spec=Session)
    
    # Mock the todo data
    mock_todo_data = Mock()
    mock_todo_data.title = "Test Todo"
    mock_todo_data.description = "Test Description"
    mock_todo_data.completed = False
    
    # Call the function
    user_id = 1
    result = TodoService.create_todo(mock_session, mock_todo_data, user_id)
    
    # Assertions
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called()
    mock_session.refresh.assert_called_once()
    
    # Verify the returned todo has the correct properties
    assert result.title == mock_todo_data.title
    assert result.user_id == user_id


def test_get_todos():
    """Unit test for getting todos"""
    # Mock the session
    mock_session = Mock(spec=Session)
    mock_session.exec.return_value.all.return_value = []
    
    # Call the function
    user_id = 1
    result, count = TodoService.get_todos(mock_session, user_id)
    
    # Verify the query was executed
    mock_session.exec.assert_called_once()
    assert result == []
    assert isinstance(count, int)


def test_update_todo():
    """Unit test for updating a todo"""
    # Mock the session and todo
    mock_session = Mock(spec=Session)
    mock_todo = Mock(spec=Todo)
    mock_todo.id = 1
    mock_todo.title = "Old Title"
    
    # Mock the query execution
    mock_session.exec.return_value.first.return_value = mock_todo
    
    # Mock the update data
    mock_update_data = Mock()
    mock_update_data.model_dump.return_value = {"title": "New Title"}
    
    # Call the function
    result = TodoService.update_todo(mock_session, 1, mock_update_data, 1)
    
    # Verify the todo was updated
    assert result.title == "New Title"
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()
    mock_session.refresh.assert_called_once()


def test_delete_todo():
    """Unit test for deleting a todo"""
    # Mock the session and todo
    mock_session = Mock(spec=Session)
    mock_todo = Mock(spec=Todo)
    mock_todo.id = 1
    
    # Mock the query execution
    mock_session.exec.return_value.first.return_value = mock_todo
    
    # Call the function
    result = TodoService.delete_todo(mock_session, 1, 1)
    
    # Verify the todo was deleted
    mock_session.delete.assert_called_once_with(mock_todo)
    mock_session.commit.assert_called_once()
    assert result is True


def test_toggle_todo_completion():
    """Unit test for toggling todo completion"""
    # Mock the session and todo
    mock_session = Mock(spec=Session)
    mock_todo = Mock(spec=Todo)
    mock_todo.id = 1
    mock_todo.completed = False
    
    # Mock the query execution
    mock_session.exec.return_value.first.return_value = mock_todo
    
    # Call the function
    result = TodoService.toggle_todo_completion(mock_session, 1, 1)
    
    # Verify the todo completion was toggled
    assert result.completed is True
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()
    mock_session.refresh.assert_called_once()