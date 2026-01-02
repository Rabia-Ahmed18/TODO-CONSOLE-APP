"""
Task dataclass definition for the Evolutionary Todo Console App.
"""
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Task:
    """
    Represents a single todo item in the application.
    
    Attributes:
        id: Integer (auto-incrementing, unique, required)
        title: String (task description, required)
        status: Boolean (True for completed, False for pending, default: False)
        priority: String (enum: "High", "Medium", "Low", default: "Medium")
        tags: List of Strings (free-form text tags, default: empty list)
        due_date: String (in format "YYYY-MM-DD HH:MM", optional)
        is_recurring: Boolean (indicates if task repeats, default: False)
        recurrence_interval: String (enum: "Daily", "Weekly", "None", default: "None")
    """
    id: int
    title: str
    status: bool = False
    priority: str = "Medium"
    tags: List[str] = None
    due_date: Optional[str] = None
    is_recurring: bool = False
    recurrence_interval: str = "None"
    
    def __post_init__(self):
        """Initialize default values after object creation."""
        if self.tags is None:
            self.tags = []
    
    def validate(self) -> bool:
        """
        Validate the task attributes based on the data model rules.
        
        Returns:
            bool: True if all validations pass, False otherwise
        """
        # Validate id is a positive integer
        if not isinstance(self.id, int) or self.id <= 0:
            return False
            
        # Validate title is not empty
        if not self.title or not isinstance(self.title, str) or not self.title.strip():
            return False
            
        # Validate priority is one of the allowed values
        if self.priority not in ["High", "Medium", "Low"]:
            return False
            
        # Validate due_date format if provided
        if self.due_date:
            from datetime import datetime
            try:
                datetime.strptime(self.due_date, "%Y-%m-%d %H:%M")
            except ValueError:
                return False
                
        # Validate recurrence_interval if is_recurring is True
        if self.is_recurring and self.recurrence_interval not in ["Daily", "Weekly"]:
            return False
            
        # Validate recurrence_interval is one of the allowed values
        if self.recurrence_interval not in ["Daily", "Weekly", "None"]:
            return False
            
        return True