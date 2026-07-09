from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.orm import relationship

from app.database import Base


class Training(Base):
    __tablename__ = "trainings"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(150), nullable=False)

    trainer_name = Column(String(100), nullable=False)

    technology = Column(String(100), nullable=False)

    duration = Column(Integer, nullable=False)

    start_date = Column(Date, nullable=False)

    end_date = Column(Date, nullable=False)

    status = Column(String(30), nullable=False)

    enrollments = relationship(
        "Enrollment",
        back_populates="training",
        cascade="all, delete"
    )

    certificates = relationship(
        "Certificate",
        back_populates="training",
        cascade="all, delete"
    )