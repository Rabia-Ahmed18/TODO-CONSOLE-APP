"""
Test suite for enhanced TodoManager with history tracking functionality.
"""
import pytest
from datetime import datetime, timedelta
from src.services.todo_manager import TodoManager


def test_task_history_tracking_on_creation():
    """Test that task creation is recorded in history."""
    todo_manager = TodoManager()
    
    # Add a task
    task = todo_manager.add_task("Test Task", priority="High", due_date="2026-01-23 10:00")
    
    # Check that history contains the creation event
    assert len(todo_manager.task_history) == 1
    history_entry = todo_manager.task_history[0]
    assert history_entry["event_type"] == "created"
    assert history_entry["task_id"] == task.id
    assert history_entry["task_details"]["title"] == "Test Task"
    assert history_entry["task_details"]["priority"] == "High"


def test_task_history_tracking_on_completion():
    """Test that task completion is recorded in history."""
    todo_manager = TodoManager()
    
    # Add and complete a task
    task = todo_manager.add_task("Test Task", priority="High", due_date="2026-01-23 10:00")
    todo_manager.complete_task(task.id)
    
    # Check that history contains both creation and completion events
    assert len(todo_manager.task_history) == 2
    creation_entry = todo_manager.task_history[0]
    completion_entry = todo_manager.task_history[1]
    
    assert creation_entry["event_type"] == "created"
    assert completion_entry["event_type"] == "completed"
    assert completion_entry["task_id"] == task.id


def test_task_history_tracking_on_deletion():
    """Test that task deletion is recorded in history."""
    todo_manager = TodoManager()
    
    # Add and delete a task
    task = todo_manager.add_task("Test Task", priority="High", due_date="2026-01-23 10:00")
    todo_manager.delete_task(task.id)
    
    # Check that history contains both creation and deletion events
    assert len(todo_manager.task_history) == 2
    creation_entry = todo_manager.task_history[0]
    deletion_entry = todo_manager.task_history[1]
    
    assert creation_entry["event_type"] == "created"
    assert deletion_entry["event_type"] == "deleted"
    assert deletion_entry["task_id"] == task.id


def test_task_history_tracking_on_update():
    """Test that task updates are recorded in history."""
    todo_manager = TodoManager()
    
    # Add and update a task
    task = todo_manager.add_task("Test Task", priority="High", due_date="2026-01-23 10:00")
    todo_manager.update_task(task.id, title="Updated Task", priority="Low")
    
    # Check that history contains creation and update events
    assert len(todo_manager.task_history) == 2
    creation_entry = todo_manager.task_history[0]
    update_entry = todo_manager.task_history[1]
    
    assert creation_entry["event_type"] == "created"
    assert update_entry["event_type"] == "updated"
    assert update_entry["task_id"] == task.id
    assert "title" in update_entry["changes"]
    assert update_entry["changes"]["title"]["from"] == "Test Task"
    assert update_entry["changes"]["title"]["to"] == "Updated Task"


def test_recurring_task_history_tracking():
    """Test that recurring task completion and creation are recorded in history."""
    todo_manager = TodoManager()
    
    # Add a recurring task and complete it
    task = todo_manager.add_task(
        "Recurring Task", 
        priority="Medium", 
        due_date="2026-01-22 10:00", 
        is_recurring=True, 
        recurrence_interval="Daily"
    )
    
    # Process the completed recurring task
    new_task = todo_manager.process_completed_recurring_task(task.id)
    
    # Check that history contains creation, completion, and new creation events
    assert len(todo_manager.task_history) == 3
    creation_entry = todo_manager.task_history[0]
    completion_entry = todo_manager.task_history[1]
    new_creation_entry = todo_manager.task_history[2]
    
    assert creation_entry["event_type"] == "created"
    assert completion_entry["event_type"] == "completed"
    assert new_creation_entry["event_type"] == "created"
    assert new_creation_entry["task_id"] == new_task.id


if __name__ == "__main__":
    pytest.main([__file__])