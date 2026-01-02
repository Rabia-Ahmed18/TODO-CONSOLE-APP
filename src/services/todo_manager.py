"""
TodoManager class with all business logic for the Evolutionary Todo Console App.
"""
from typing import List, Optional, Dict
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'models'))
from task import Task
from datetime import datetime, timedelta


class TodoManager:
    """
    Service class that manages the collection of tasks.
    
    Attributes:
        tasks: List of Task objects (the in-memory storage)
        next_id: Integer (tracks the next available ID for auto-increment)
    """
    
    def __init__(self):
        """Initialize the TodoManager with empty task list and starting ID."""
        self.tasks: List[Task] = []
        self.next_id: int = 1
    
    def add_task(
        self,
        title: str,
        priority: str = "Medium",
        tags: List[str] = None,
        due_date: Optional[str] = None,
        is_recurring: bool = False,
        recurrence_interval: str = "None"
    ) -> Task:
        """
        Creates and adds a new task.
        
        Args:
            title: Task title
            priority: Task priority ("High", "Medium", "Low")
            tags: List of tags for the task
            due_date: Due date in format "YYYY-MM-DD HH:MM"
            is_recurring: Whether the task repeats
            recurrence_interval: Interval for recurrence ("Daily", "Weekly", "None")
            
        Returns:
            Task: The newly created task
        """
        if tags is None:
            tags = []
        
        task = Task(
            id=self.next_id,
            title=title,
            status=False,  # Default to pending
            priority=priority,
            tags=tags,
            due_date=due_date,
            is_recurring=is_recurring,
            recurrence_interval=recurrence_interval
        )
        
        # Validate the task before adding
        if not task.validate():
            raise ValueError("Invalid task data")
        
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            Task: The task with the given ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
        due_date: Optional[Optional[str]] = None
    ) -> bool:
        """
        Updates an existing task.
        
        Args:
            task_id: ID of the task to update
            title: New title (optional)
            priority: New priority (optional)
            tags: New tags (optional)
            due_date: New due date (optional)
            
        Returns:
            bool: True if task was updated, False if task not found
        """
        task = self.get_task(task_id)
        if not task:
            return False
        
        if title is not None:
            task.title = title
        if priority is not None:
            task.priority = priority
        if tags is not None:
            task.tags = tags
        if due_date is not None:
            task.due_date = due_date
        
        # Re-validate the updated task
        if not task.validate():
            raise ValueError("Invalid task data after update")
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task by ID.
        
        Args:
            task_id: ID of the task to remove
            
        Returns:
            bool: True if task was removed, False if task not found
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def complete_task(self, task_id: int) -> bool:
        """
        Toggles a task's status to completed.
        
        Args:
            task_id: ID of the task to mark as completed
            
        Returns:
            bool: True if task was marked as completed, False if task not found
        """
        task = self.get_task(task_id)
        if task:
            task.status = True
            return True
        return False
    
    def list_tasks(
        self,
        filter_status: Optional[bool] = None,
        filter_priority: Optional[str] = None,
        sort_by: Optional[str] = None
    ) -> List[Task]:
        """
        Returns filtered and sorted tasks.
        
        Args:
            filter_status: Filter by status (True for completed, False for pending, None for all)
            filter_priority: Filter by priority ("High", "Medium", "Low", None for all)
            sort_by: Sort by "priority", "id", or None for no sorting
            
        Returns:
            List[Task]: List of tasks matching the filters and sort criteria
        """
        # Apply filters
        filtered_tasks = self.tasks
        
        if filter_status is not None:
            filtered_tasks = [task for task in filtered_tasks if task.status == filter_status]
        
        if filter_priority is not None:
            filtered_tasks = [task for task in filtered_tasks if task.priority == filter_priority]
        
        # Apply sorting
        if sort_by == "priority":
            # Define priority order: High > Medium > Low
            priority_order = {"High": 0, "Medium": 1, "Low": 2}
            filtered_tasks = sorted(filtered_tasks, key=lambda t: priority_order.get(t.priority, 3))
        elif sort_by == "id":
            filtered_tasks = sorted(filtered_tasks, key=lambda t: t.id)
        
        return filtered_tasks
    
    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Returns tasks matching the keyword in title or tags.

        Args:
            keyword: Search term to match in title or tags

        Returns:
            List[Task]: List of tasks containing the keyword in title or tags
        """
        keyword_lower = keyword.lower()
        matching_tasks = []
        seen_task_ids = set()  # Track task IDs to avoid duplicates

        for task in self.tasks:
            # Check if keyword is in title (case-insensitive)
            if keyword_lower in task.title.lower():
                if task.id not in seen_task_ids:
                    matching_tasks.append(task)
                    seen_task_ids.add(task.id)
                continue

            # Check if keyword is in any of the tags (case-insensitive)
            for tag in task.tags:
                if keyword_lower in tag.lower():
                    if task.id not in seen_task_ids:
                        matching_tasks.append(task)
                        seen_task_ids.add(task.id)
                    break

        return matching_tasks
    
    def get_due_reminders(self) -> List[Task]:
        """
        Returns tasks due within 24 hours or overdue.

        Returns:
            List[Task]: List of tasks due within the next 24 hours or overdue
        """
        if not self.tasks:
            return []

        now = datetime.now()
        tomorrow = now + timedelta(days=1)

        due_tasks = []
        for task in self.tasks:
            if task.due_date:
                try:
                    due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")
                    # Check if the task is overdue or due within the next 24 hours
                    if due_datetime <= tomorrow:  # Includes overdue tasks and tasks due in next 24h
                        due_tasks.append(task)
                except ValueError:
                    # Invalid date format, skip this task
                    continue

        return due_tasks
    
    def process_completed_recurring_task(self, task_id: int) -> Optional[Task]:
        """
        Handles recurrence logic when a task is completed.

        Args:
            task_id: ID of the completed recurring task

        Returns:
            Task: The new task instance created, or None if task not found or not recurring
        """
        task = self.get_task(task_id)
        if not task or not task.is_recurring or task.recurrence_interval == "None":
            # If the task is not recurring, just mark it as completed
            if task:
                task.status = True
            return None

        # Mark the original task as completed but keep it
        task.status = True
        task.is_recurring = False  # The original task stops recurring

        # Create a new task with updated due date
        if task.due_date:
            try:
                due_datetime = datetime.strptime(task.due_date, "%Y-%m-%d %H:%M")

                # Calculate next due date based on recurrence interval
                if task.recurrence_interval == "Daily":
                    next_due = due_datetime + timedelta(days=1)
                elif task.recurrence_interval == "Weekly":
                    next_due = due_datetime + timedelta(weeks=1)
                else:
                    # Should not happen due to validation, but just in case
                    return None

                # Create new task with the next due date
                new_task = Task(
                    id=self.next_id,
                    title=task.title,
                    status=False,  # New task starts as pending
                    priority=task.priority,
                    tags=task.tags,
                    due_date=next_due.strftime("%Y-%m-%d %H:%M"),
                    is_recurring=True,  # New task continues recurring
                    recurrence_interval=task.recurrence_interval
                )

                self.tasks.append(new_task)
                self.next_id += 1
                return new_task
            except ValueError:
                # Invalid date format, return None
                return None

        # If no due date, create a new task without a due date
        new_task = Task(
            id=self.next_id,
            title=task.title,
            status=False,  # New task starts as pending
            priority=task.priority,
            tags=task.tags,
            due_date=None,
            is_recurring=True,  # New task continues recurring
            recurrence_interval=task.recurrence_interval
        )

        self.tasks.append(new_task)
        self.next_id += 1
        return new_task