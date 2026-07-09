from sqlalchemy import Column, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy import Column, String

from app.database import Base


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    training_id = Column(
        Integer,
        ForeignKey("trainings.id"),
        nullable=False
    )

    enrollment_date = Column(Date, nullable=False)

    completion_status = Column(String(30), nullable=False)

    employee = relationship(
        "User",
        back_populates="enrollments"
    )

    training = relationship(
        "Training",
        back_populates="enrollments"
    )