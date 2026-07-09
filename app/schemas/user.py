from pydantic import BaseModel, EmailStr
from enum import Enum


class UserRole(str, Enum):
    Admin = "Admin"
    Trainer = "Trainer"
    Employee = "Employee"


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: UserRole


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: UserRole
    is_active: bool

    class Config:
        from_attributes = True