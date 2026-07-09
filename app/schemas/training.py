from datetime import date
from enum import Enum
from pydantic import BaseModel


class TrainingStatus(str, Enum):
    Upcoming = "Upcoming"
    Ongoing = "Ongoing"
    Completed = "Completed"


class TrainingCreate(BaseModel):
    title: str
    trainer_name: str
    technology: str
    duration: int
    start_date: date
    end_date: date
    status: TrainingStatus


class TrainingUpdate(BaseModel):
    title: str | None = None
    trainer_name: str | None = None
    technology: str | None = None
    duration: int | None = None
    start_date: date | None = None
    end_date: date | None = None
    status: TrainingStatus | None = None


class TrainingResponse(BaseModel):
    id: int
    title: str
    trainer_name: str
    technology: str
    duration: int
    start_date: date
    end_date: date
    status: TrainingStatus

    class Config:
        from_attributes = True