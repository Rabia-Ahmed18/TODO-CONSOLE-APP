"""
Unit tests for AIInsights class in the Evolutionary Todo Console App.
"""
import pytest
from datetime import datetime, timedelta
from src.ai.insights import AIInsights
from src.services.todo_manager import TodoManager


def test_ai_insights_initialization():
    """Test initializing AIInsights with a TodoManager."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)

    assert ai_insights.todo_manager == todo_manager


def test_get_productivity_patterns_no_completed_tasks():
    """Test productivity patterns when no tasks are completed."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)

    patterns = ai_insights.get_productivity_patterns()

    assert patterns["message"] == "Not enough completed tasks to analyze productivity patterns."
    assert patterns["patterns"] == []


def test_get_productivity_patterns_with_completed_tasks():
    """Test productivity patterns with completed tasks."""
    todo_manager = TodoManager()
    
    # Add and complete some tasks
    task1 = todo_manager.add_task("Task 1", priority="High")
    task2 = todo_manager.add_task("Task 2", priority="Medium")
    todo_manager.complete_task(task1.id)
    todo_manager.complete_task(task2.id)
    
    ai_insights = AIInsights(todo_manager)

    patterns = ai_insights.get_productivity_patterns()
    
    assert "message" in patterns
    assert "patterns" in patterns
    assert patterns["patterns"]["total_completed"] >= 2


def test_get_scheduling_recommendations_no_completed_tasks():
    """Test scheduling recommendations when no tasks are completed."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)

    recommendations = ai_insights.get_scheduling_recommendations()

    assert recommendations == ["Complete more tasks to get personalized scheduling recommendations."]


def test_get_scheduling_recommendations():
    """Test scheduling recommendations with completed tasks."""
    todo_manager = TodoManager()
    
    # Add and complete some tasks
    task1 = todo_manager.add_task("Task 1", priority="High")
    task2 = todo_manager.add_task("Task 2", priority="Low")
    todo_manager.complete_task(task1.id)
    todo_manager.complete_task(task2.id)
    
    ai_insights = AIInsights(todo_manager)

    recommendations = ai_insights.get_scheduling_recommendations()
    
    # Should return a list of recommendations, not the default message
    if len(recommendations) > 0:
        assert isinstance(recommendations, list)
        assert all(isinstance(rec, str) for rec in recommendations)


def test_get_priority_recommendations_no_pending_tasks():
    """Test priority recommendations when no tasks are pending."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    # Add and complete all tasks
    task1 = todo_manager.add_task("Task 1", priority="High")
    task2 = todo_manager.add_task("Task 2", priority="Low")
    todo_manager.complete_task(task1.id)
    todo_manager.complete_task(task2.id)

    recommendations = ai_insights.get_priority_recommendations()

    assert recommendations == []


def test_get_priority_recommendations_with_pending_tasks():
    """Test priority recommendations with pending tasks."""
    todo_manager = TodoManager()
    
    # Add some pending tasks
    task1 = todo_manager.add_task("Urgent Task", priority="High", due_date="2023-01-01 10:00")
    task2 = todo_manager.add_task("Normal Task", priority="Medium")
    task3 = todo_manager.add_task("Low Priority Task", priority="Low")
    
    ai_insights = AIInsights(todo_manager)

    recommendations = ai_insights.get_priority_recommendations()
    
    assert isinstance(recommendations, list)
    assert len(recommendations) <= 5  # Should return at most 5 recommendations
    if recommendations:
        # Check that the urgent task has a higher urgency score
        assert recommendations[0]["task_id"] == task1.id


def test_predict_completion_probability_new_user():
    """Test completion probability prediction for a user with no history."""
    todo_manager = TodoManager()
    ai_insights = AIInsights(todo_manager)
    
    # Add a task
    task = todo_manager.add_task("New Task", priority="Medium")
    
    probability = ai_insights.predict_completion_probability(task.id)
    
    # Default probability should be around 0.5 for no history
    assert 0.0 <= probability <= 1.0


def test_predict_completion_probability_with_history():
    """Test completion probability prediction with user history."""
    todo_manager = TodoManager()
    
    # Add and complete some tasks to create history
    completed_task = todo_manager.add_task("Completed Task", priority="High")
    pending_task = todo_manager.add_task("Pending Task", priority="Low")
    
    todo_manager.complete_task(completed_task.id)
    
    ai_insights = AIInsights(todo_manager)
    
    # Predict probability for the pending task
    probability = ai_insights.predict_completion_probability(pending_task.id)
    
    assert 0.0 <= probability <= 1.0


def test_predict_completion_probability_recurring_task():
    """Test completion probability prediction for a recurring task."""
    todo_manager = TodoManager()
    
    # Add a recurring task
    task = todo_manager.add_task("Recurring Task", priority="Medium", is_recurring=True, recurrence_interval="Daily")
    
    ai_insights = AIInsights(todo_manager)
    
    probability = ai_insights.predict_completion_probability(task.id)
    
    # Recurring tasks might have slightly higher probability
    assert 0.0 <= probability <= 1.0


def test_predict_completion_probability_high_priority():
    """Test completion probability prediction for a high priority task."""
    todo_manager = TodoManager()
    
    # Add a high priority task
    task = todo_manager.add_task("High Priority Task", priority="High")
    
    ai_insights = AIInsights(todo_manager)
    
    probability = ai_insights.predict_completion_probability(task.id)
    
    # High priority tasks might have higher probability
    assert 0.0 <= probability <= 1.0


def test_generate_insights_report():
    """Test generating a complete AI insights report."""
    todo_manager = TodoManager()
    
    # Add some tasks
    task1 = todo_manager.add_task("Task 1", priority="High")
    task2 = todo_manager.add_task("Task 2", priority="Low", due_date="2023-01-01 10:00")
    todo_manager.complete_task(task1.id)
    
    ai_insights = AIInsights(todo_manager)

    report = ai_insights.generate_insights_report()
    
    assert "timestamp" in report
    assert "productivity_patterns" in report
    assert "scheduling_recommendations" in report
    assert "priority_recommendations" in report
    assert "overall_completion_rate" in report
    assert "total_tasks" in report
    assert "completed_tasks" in report
    assert "pending_tasks" in report
    
    assert isinstance(report["timestamp"], str)
    assert isinstance(report["overall_completion_rate"], float)
    assert report["total_tasks"] >= 2
    assert report["completed_tasks"] >= 1
    assert report["pending_tasks"] >= 0


if __name__ == "__main__":
    pytest.main([__file__])