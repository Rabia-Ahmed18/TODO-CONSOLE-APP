"""
Unit test for priority and tag functionality in the Evolutionary Todo Console App.
"""
import pytest
from src.services.todo_manager import TodoManager


def test_add_task_with_priority_and_tags():
    """Test adding a task with priority and tags."""
    manager = TodoManager()
    
    task = manager.add_task(
        title="Test task",
        priority="High",
        tags=["work", "urgent"]
    )
    
    assert task.priority == "High"
    assert "work" in task.tags
    assert "urgent" in task.tags


def test_update_task_priority_and_tags():
    """Test updating a task's priority and tags."""
    manager = TodoManager()
    task = manager.add_task("Original task")
    
    success = manager.update_task(
        task_id=task.id,
        title="Updated task",
        priority="Low",
        tags=["home", "personal"]
    )
    
    assert success == True
    assert task.priority == "Low"
    assert "home" in task.tags
    assert "personal" in task.tags


def test_search_tasks_by_title():
    """Test searching tasks by keyword in title."""
    manager = TodoManager()
    task1 = manager.add_task("Buy grocery items")
    task2 = manager.add_task("Walk the dog")
    task3 = manager.add_task("Grocery shopping")

    results = manager.search_tasks("grocery")

    assert len(results) == 2
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_tasks_by_tag():
    """Test searching tasks by keyword in tags."""
    manager = TodoManager()
    task1 = manager.add_task("Task 1", tags=["work", "project"])
    task2 = manager.add_task("Task 2", tags=["home", "personal"])
    task3 = manager.add_task("Task 3", tags=["work", "urgent"])
    
    results = manager.search_tasks("work")
    
    assert len(results) == 2
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_search_tasks_case_insensitive():
    """Test that search is case-insensitive."""
    manager = TodoManager()
    task1 = manager.add_task("GROCERY shopping")
    task2 = manager.add_task("Walk the dog")
    task3 = manager.add_task("grocery list")
    
    results = manager.search_tasks("Grocery")
    
    assert len(results) == 2
    result_ids = [task.id for task in results]
    assert task1.id in result_ids
    assert task3.id in result_ids
    assert task2.id not in result_ids


def test_filter_tasks_by_priority():
    """Test filtering tasks by priority."""
    manager = TodoManager()
    task1 = manager.add_task("High priority task", priority="High")
    task2 = manager.add_task("Medium priority task", priority="Medium")
    task3 = manager.add_task("Low priority task", priority="Low")
    
    high_priority_tasks = manager.list_tasks(filter_priority="High")
    
    assert len(high_priority_tasks) == 1
    assert high_priority_tasks[0].id == task1.id


def test_sort_tasks_by_priority():
    """Test sorting tasks by priority."""
    manager = TodoManager()
    task_low = manager.add_task("Low priority task", priority="Low")
    task_high = manager.add_task("High priority task", priority="High")
    task_medium = manager.add_task("Medium priority task", priority="Medium")

    sorted_tasks = manager.list_tasks(sort_by="priority")

    # High priority should come first, then Medium, then Low
    assert len(sorted_tasks) == 3
    assert sorted_tasks[0].id == task_high.id
    assert sorted_tasks[1].id == task_medium.id
    assert sorted_tasks[2].id == task_low.id


def test_process_completed_recurring_task_daily():
    """Test processing a completed daily recurring task."""
    manager = TodoManager()
    task = manager.add_task(
        title="Daily task",
        due_date="2023-12-25 10:00",
        is_recurring=True,
        recurrence_interval="Daily"
    )

    new_task = manager.process_completed_recurring_task(task.id)

    # Original task should be completed and non-recurring
    assert task.status == True
    assert task.is_recurring == False

    # New task should be created
    assert new_task is not None
    assert new_task.title == "Daily task"
    assert new_task.status == False  # New task starts as pending
    assert new_task.is_recurring == True  # New task continues recurring
    assert new_task.recurrence_interval == "Daily"

    # New task should have due date one day after original
    from datetime import datetime, timedelta
    original_due = datetime.strptime("2023-12-25 10:00", "%Y-%m-%d %H:%M")
    expected_new_due = original_due + timedelta(days=1)
    expected_due_str = expected_new_due.strftime("%Y-%m-%d %H:%M")
    assert new_task.due_date == expected_due_str


def test_process_completed_recurring_task_weekly():
    """Test processing a completed weekly recurring task."""
    manager = TodoManager()
    task = manager.add_task(
        title="Weekly task",
        due_date="2023-12-25 10:00",
        is_recurring=True,
        recurrence_interval="Weekly"
    )

    new_task = manager.process_completed_recurring_task(task.id)

    # Original task should be completed and non-recurring
    assert task.status == True
    assert task.is_recurring == False

    # New task should be created
    assert new_task is not None
    assert new_task.title == "Weekly task"
    assert new_task.status == False  # New task starts as pending
    assert new_task.is_recurring == True  # New task continues recurring
    assert new_task.recurrence_interval == "Weekly"

    # New task should have due date one week after original
    from datetime import datetime, timedelta
    original_due = datetime.strptime("2023-12-25 10:00", "%Y-%m-%d %H:%M")
    expected_new_due = original_due + timedelta(weeks=1)
    expected_due_str = expected_new_due.strftime("%Y-%m-%d %H:%M")
    assert new_task.due_date == expected_due_str


def test_process_completed_non_recurring_task():
    """Test processing a completed non-recurring task."""
    manager = TodoManager()
    task = manager.add_task(
        title="Non-recurring task",
        due_date="2023-12-25 10:00",
        is_recurring=False
    )

    new_task = manager.process_completed_recurring_task(task.id)

    # Should return None for non-recurring tasks
    assert new_task is None

    # Original task should still be completed
    assert task.status == True


def test_get_due_reminders():
    """Test getting tasks due within 24 hours."""
    manager = TodoManager()

    # Add a task due in 12 hours (should appear in reminders)
    from datetime import datetime, timedelta
    due_in_12_hours = (datetime.now() + timedelta(hours=12)).strftime("%Y-%m-%d %H:%M")
    task_due_soon = manager.add_task(
        title="Due soon",
        due_date=due_in_12_hours
    )

    # Add a task due in 36 hours (should not appear in reminders)
    due_in_36_hours = (datetime.now() + timedelta(hours=36)).strftime("%Y-%m-%d %H:%M")
    manager.add_task(
        title="Due later",
        due_date=due_in_36_hours
    )

    # Add a task already overdue (should appear in reminders)
    overdue = (datetime.now() - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M")
    task_overdue = manager.add_task(
        title="Overdue",
        due_date=overdue
    )

    due_tasks = manager.get_due_reminders()

    # Should contain the task due soon and the overdue task
    assert len(due_tasks) == 2
    due_task_ids = [task.id for task in due_tasks]
    assert task_due_soon.id in due_task_ids
    assert task_overdue.id in due_task_ids