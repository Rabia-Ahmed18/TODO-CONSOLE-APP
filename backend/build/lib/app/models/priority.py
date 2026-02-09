from enum import Enum


class PriorityEnum(str, Enum):
    """
    Enum for priority levels of todo items.
    """
    low = "Low"
    medium = "Medium"
    high = "High"