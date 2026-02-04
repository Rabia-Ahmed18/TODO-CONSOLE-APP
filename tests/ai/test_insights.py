"""
Test suite for AI insights functionality in the Evolutionary Todo Console App.
"""
import pytest
from datetime import datetime, timedelta
from src.services.todo_manager import TodoManager
from src.ai.insights import AIInsights


def test_ai_insights_initialization():
    """Test that AIInsights initializes correctly with TodoManager."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    assert ai_insights.todo_manager == todo_manager


def test_productivity_patterns_with_no_tasks():
    """Test productivity patterns analysis when no tasks exist."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    patterns = ai_insights.get_productivity_patterns()
    
    assert "Not enough completed tasks" in patterns["message"]
    assert patterns["patterns"] == []


def test_productivity_patterns_with_completed_tasks():
    """Test productivity patterns analysis with completed tasks."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    # Add and complete some tasks
    task1 = todo_manager.add_task("Task 1", priority="High", due_date="2026-01-22 10:00")
    task2 = todo_manager.add_task("Task 2", priority="Medium", due_date="2026-01-23 15:00")
    task3 = todo_manager.add_task("Task 3", priority="Low", due_date="2026-01-24 09:00")
    
    # Complete the tasks
    todo_manager.complete_task(task1.id)
    todo_manager.complete_task(task2.id)
    todo_manager.complete_task(task3.id)
    
    patterns = ai_insights.get_productivity_patterns()
    
    assert "patterns" in patterns
    assert patterns["patterns"]["total_completed"] == 3


def test_scheduling_recommendations():
    """Test scheduling recommendations."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    recommendations = ai_insights.get_scheduling_recommendations()
    
    # Should have at least one recommendation when no tasks exist
    assert len(recommendations) >= 1
    assert "Complete more tasks" in recommendations[0]


def test_priority_recommendations():
    """Test priority recommendations."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    # Add some pending tasks
    task1 = todo_manager.add_task("Urgent Task", priority="High", due_date="2026-01-22 10:00")
    task2 = todo_manager.add_task("Less Urgent Task", priority="Low", due_date="2026-02-01 10:00")
    
    recommendations = ai_insights.get_priority_recommendations()
    
    # Should have recommendations for pending tasks
    assert len(recommendations) >= 1
    assert recommendations[0]["task_id"] in [task1.id, task2.id]


def test_predict_completion_probability():
    """Test completion probability prediction."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    # Add a task
    task = todo_manager.add_task("Test Task", priority="Medium", due_date="2026-01-23 10:00")
    
    probability = ai_insights.predict_completion_probability(task.id)
    
    # Probability should be between 0 and 1
    assert 0.0 <= probability <= 1.0


def test_generate_insights_report():
    """Test generating a comprehensive insights report."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    # Add and complete some tasks
    task1 = todo_manager.add_task("Task 1", priority="High", due_date="2026-01-22 10:00")
    task2 = todo_manager.add_task("Task 2", priority="Medium", due_date="2026-01-23 15:00")
    
    todo_manager.complete_task(task1.id)
    
    report = ai_insights.generate_insights_report()
    
    # Check that report contains expected keys
    assert "timestamp" in report
    assert "productivity_patterns" in report
    assert "scheduling_recommendations" in report
    assert "priority_recommendations" in report
    assert "overall_completion_rate" in report
    assert report["completed_tasks"] == 1
    assert report["total_tasks"] == 2


if __name__ == "__main__":
    pytest.main([__file__])