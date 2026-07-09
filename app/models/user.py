from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False, index=True)

    password = Column(String(255), nullable=False)

    role = Column(String(20), nullable=False)

    is_active = Column(Boolean, default=True)

    enrollments = relationship(
        "Enrollment",
        back_populates="employee",
        cascade="all, delete"
    )

    certificates = relationship(
        "Certificate",
        back_populates="employee",
        cascade="all, delete"
    )