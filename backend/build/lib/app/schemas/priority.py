from pydantic import BaseModel
from ..models.priority import PriorityEnum


class PriorityRead(BaseModel):
    """
    Schema for reading priority values.
    """
    value: PriorityEnum
    label: str

    @classmethod
    def from_enum(cls, priority: PriorityEnum):
        label_map = {
            PriorityEnum.low: "Low",
            PriorityEnum.medium: "Medium",
            PriorityEnum.high: "High"
        }
        return cls(value=priority, label=label_map[priority])