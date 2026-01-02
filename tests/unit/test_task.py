"""
Unit tests for Task dataclass in the Evolutionary Todo Console App.
"""
import pytest
from src.models.task import Task


def test_task_creation():
    """Test creating a basic task with default values."""
    task = Task(id=1, title="Test task")
    
    assert task.id == 1
    assert task.title == "Test task"
    assert task.status == False  # Default is pending
    assert task.priority == "Medium"  # Default priority
    assert task.tags == []  # Default empty list
    assert task.due_date is None  # Default no due date
    assert task.is_recurring == False  # Default not recurring
    assert task.recurrence_interval == "None"  # Default no recurrence


def test_task_with_all_attributes():
    """Test creating a task with all attributes specified."""
    task = Task(
        id=1,
        title="Test task",
        status=True,
        priority="High",
        tags=["work", "urgent"],
        due_date="2023-12-25 10:00",
        is_recurring=True,
        recurrence_interval="Daily"
    )
    
    assert task.id == 1
    assert task.title == "Test task"
    assert task.status == True
    assert task.priority == "High"
    assert task.tags == ["work", "urgent"]
    assert task.due_date == "2023-12-25 10:00"
    assert task.is_recurring == True
    assert task.recurrence_interval == "Daily"


def test_task_validation_valid():
    """Test validation of a valid task."""
    task = Task(
        id=1,
        title="Valid task",
        priority="High",
        due_date="2023-12-25 10:00",
        is_recurring=True,
        recurrence_interval="Daily"
    )
    
    assert task.validate() == True


def test_task_validation_invalid_id():
    """Test validation fails with invalid ID."""
    task = Task(
        id=-1,  # Invalid ID
        title="Test task"
    )
    
    assert task.validate() == False


def test_task_validation_empty_title():
    """Test validation fails with empty title."""
    task = Task(
        id=1,
        title=""  # Empty title
    )
    
    assert task.validate() == False


def test_task_validation_invalid_priority():
    """Test validation fails with invalid priority."""
    task = Task(
        id=1,
        title="Test task",
        priority="Invalid"  # Invalid priority
    )
    
    assert task.validate() == False


def test_task_validation_invalid_due_date():
    """Test validation fails with invalid due date format."""
    task = Task(
        id=1,
        title="Test task",
        due_date="invalid-date-format"  # Invalid date
    )
    
    assert task.validate() == False


def test_task_validation_invalid_recurrence():
    """Test validation fails with invalid recurrence when is_recurring is True."""
    task = Task(
        id=1,
        title="Test task",
        is_recurring=True,
        recurrence_interval="Invalid"  # Invalid recurrence
    )
    
    assert task.validate() == False