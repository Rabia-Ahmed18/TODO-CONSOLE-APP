"""
AIInsights class with algorithms for analyzing task data and providing intelligent recommendations
in the Evolutionary Todo Console App.
"""

from collections import Counter, defaultdict
from datetime import datetime
from typing import Dict, List
import os
import statistics
import sys

# Add the models directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "models"))  # noqa: E402

# Import Task after adding the path
from task import Task  # noqa: F401


class AIInsights:
    """
    Service class that analyzes task data to provide intelligent recommendations and insights.

    Features:
    - Productivity pattern analysis
    - Optimal scheduling recommendations
    - Priority suggestions based on historical data
    - Predictive analytics for task completion
    """

    def __init__(self, todo_manager):
        """
        Initialize AIInsights with access to the TodoManager.

        Args:
            todo_manager: Instance of TodoManager to analyze task data
        """
        self.todo_manager = todo_manager

    def get_productivity_patterns(self) -> Dict:
        """
        Analyze task completion patterns to identify productivity trends.

        Returns:
            Dictionary containing productivity insights
        """
        completed_tasks = [task for task in self.todo_manager.tasks if task.status]

        if not completed_tasks:
            return {"message": "Not enough completed tasks to analyze productivity patterns.", "patterns": []}

        # Analyze completion by day of week
        day_counts = defaultdict(int)
        for task in completed_tasks:
            if task.due_date:
                try:
                    due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                    day_of_week = due_datetime.weekday()  # Monday is 0, Sunday is 6
                    day_counts[day_of_week] += 1
                except ValueError:
                    continue

        # Find the most productive day
        most_productive_day = max(day_counts.items(), key=lambda x: x[1]) if day_counts else (None, 0)
        days_map = {0: "Monday", 1: "Tuesday", 2: "Wednesday", 3: "Thursday", 4: "Friday", 5: "Saturday", 6: "Sunday"}

        # Analyze completion by priority
        priority_completion = Counter([task.priority for task in completed_tasks])

        # Calculate average completion time
        completion_times = []
        for task in completed_tasks:
            if task.due_date:
                try:
                    due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                    # For completed tasks, we could compare due date with completion date if tracked
                    # For now, we'll just note the due date
                    completion_times.append((due_datetime, datetime.now()))
                except ValueError:
                    continue

        avg_completion_hours = 0
        if completion_times:
            total_hours = sum([(now - due).total_seconds() / 3600 for due, now in completion_times])
            avg_completion_hours = total_hours / len(completion_times)

        insights = {
            "most_productive_day": days_map.get(most_productive_day[0]),
            "completion_by_priority": dict(priority_completion),
            "average_completion_hours": round(avg_completion_hours, 2),
            "total_completed": len(completed_tasks),
        }

        return {
            "message": (f"You tend to complete {insights['most_productive_day']} tasks most often."),
            "patterns": insights,
        }

    def get_scheduling_recommendations(self) -> List[str]:
        """
        Provide recommendations for optimal task scheduling based on historical data.

        Returns:
            List of scheduling recommendations
        """
        completed_tasks = [task for task in self.todo_manager.tasks if task.status]

        if not completed_tasks:
            return ["Complete more tasks to get personalized scheduling recommendations."]

        recommendations = []

        # Analyze when tasks were typically scheduled vs when they were completed
        completion_delays = []  # Positive means completed after due date, negative means early
        for task in completed_tasks:
            if task.due_date:
                try:
                    due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                    # For now, we'll use current time as completion time
                    # (would need actual completion time in a real system)
                    delay = (datetime.now() - due_datetime).total_seconds() / 3600  # in hours
                    completion_delays.append(delay)
                except ValueError:
                    continue

        if completion_delays:
            avg_delay = statistics.mean(completion_delays)

            if avg_delay > 2:  # More than 2 hours late on average
                recommendations.append(
                    "You tend to complete tasks later than scheduled. Consider scheduling tasks earlier."
                )
            elif avg_delay < -2:  # More than 2 hours early on average
                recommendations.append(
                    "You tend to complete tasks earlier than scheduled. You might be underestimating your efficiency."
                )

        # Analyze priority distribution
        priority_counts = Counter([task.priority for task in completed_tasks])
        total_tasks = len(completed_tasks)

        for priority, count in priority_counts.items():
            percentage = (count / total_tasks) * 100
            if percentage > 60 and priority == "High":
                recommendations.append(
                    f"You complete many high-priority tasks ({percentage:.1f}%). "
                    "Consider if some could be medium priority to reduce stress."
                )
            elif percentage > 60 and priority == "Low":
                recommendations.append(
                    f"You complete many low-priority tasks ({percentage:.1f}%). "
                    "Consider if some should be medium or high priority."
                )

        if not recommendations:
            recommendations.append("Your scheduling patterns look balanced. Keep up the good work!")

        return recommendations

    def get_priority_recommendations(self) -> List[Dict]:
        """
        Suggest which pending tasks should be prioritized based on due dates and other factors.

        Returns:
            List of dictionaries with task ID and reason for priority recommendation
        """
        pending_tasks = [task for task in self.todo_manager.tasks if not task.status]

        if not pending_tasks:
            return []

        # Sort by urgency (due date) and priority
        urgent_tasks = []

        for task in pending_tasks:
            urgency_score = 0

            # Factor 1: Time until due date (higher score for closer due dates)
            if task.due_date:
                try:
                    due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                    time_diff = (due_datetime - datetime.now()).total_seconds() / 3600  # in hours

                    if time_diff < 0:  # Overdue
                        urgency_score += 100
                    elif time_diff < 24:  # Due in less than 24 hours
                        urgency_score += 50
                    elif time_diff < 7 * 24:  # Due in less than a week
                        urgency_score += 20
                    else:
                        urgency_score += 5
                except ValueError:
                    pass

            # Factor 2: Priority level (high priority gets bonus)
            if task.priority == "High":
                urgency_score += 30
            elif task.priority == "Medium":
                urgency_score += 10

            # Factor 3: Recurring tasks (might need attention)
            if task.is_recurring:
                urgency_score += 15

            urgent_tasks.append(
                {"task_id": task.id, "title": task.title, "urgency_score": urgency_score, "due_date": task.due_date}
            )

        # Sort by urgency score (highest first)
        urgent_tasks.sort(key=lambda x: x["urgency_score"], reverse=True)

        # Return top 5 recommendations
        return urgent_tasks[:5]

    def predict_completion_probability(self, task_id: int) -> float:
        """
        Predict the probability of completing a task based on historical patterns.

        Args:
            task_id: ID of the task to predict

        Returns:
            Float representing probability (0.0 to 1.0) of completing the task
        """
        task = self.todo_manager.get_task(task_id)
        if not task:
            return 0.0

        # Base probability calculation based on user's historical completion rate
        all_tasks = self.todo_manager.tasks
        if not all_tasks:
            return 0.5  # Default 50% if no history

        completed_count = len([t for t in all_tasks if t.status])
        base_probability = completed_count / len(all_tasks)

        # Adjust based on task characteristics
        adjustment = 0.0

        # If it's a recurring task, user might be more likely to complete it
        if task.is_recurring:
            adjustment += 0.1

        # If it's high priority, user might be more motivated
        if task.priority == "High":
            adjustment += 0.05
        elif task.priority == "Low":
            adjustment -= 0.05

        # If it's overdue, probability might decrease
        if task.due_date:
            try:
                due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                if datetime.now() > due_datetime:
                    adjustment -= 0.1  # Decrease probability for overdue tasks
            except ValueError:
                pass

        adjusted_probability = base_probability + adjustment
        # Clamp between 0 and 1
        return max(0.0, min(1.0, adjusted_probability))

    def generate_insights_report(self) -> Dict:
        """
        Generate a comprehensive AI insights report combining all analyses.

        Returns:
            Dictionary containing all AI-generated insights
        """
        productivity_patterns = self.get_productivity_patterns()
        scheduling_recommendations = self.get_scheduling_recommendations()
        priority_recommendations = self.get_priority_recommendations()

        # Get completion statistics
        all_tasks = self.todo_manager.tasks
        if all_tasks:
            completed_count = len([t for t in all_tasks if t.status])
            completion_rate = completed_count / len(all_tasks)
        else:
            completion_rate = 0.0

        report = {
            "timestamp": datetime.now().isoformat(),
            "productivity_patterns": productivity_patterns,
            "scheduling_recommendations": scheduling_recommendations,
            "priority_recommendations": priority_recommendations,
            "overall_completion_rate": completion_rate,
            "total_tasks": len(all_tasks),
            "completed_tasks": completed_count,
            "pending_tasks": len(all_tasks) - completed_count,
        }

        return report
