from pydantic import BaseModel, Field, validator
from typing import Optional
from enum import Enum


class TaskStatus(str, Enum):
    new = "new"
    in_progress = "in_progress"
    done = "done"


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str] = None
    status: TaskStatus

    @validator("title")
    def title_not_empty(cls, value: str):
        if not value.strip():
            raise ValueError("Title cannot be empty")
        return value


class Task(TaskCreate):
    id: int