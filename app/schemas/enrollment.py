from datetime import date
from enum import Enum
from pydantic import BaseModel


class CompletionStatus(str, Enum):
    Enrolled = "Enrolled"
    InProgress = "In Progress"
    Completed = "Completed"
    Failed = "Failed"


class EnrollmentCreate(BaseModel):
    employee_id: int
    training_id: int
    enrollment_date: date
    completion_status: CompletionStatus


class EnrollmentUpdate(BaseModel):
    completion_status: CompletionStatus


class EnrollmentResponse(BaseModel):
    id: int
    employee_id: int
    training_id: int
    enrollment_date: date
    completion_status: CompletionStatus

    class Config:
        from_attributes = True