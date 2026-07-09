from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Certificate(Base):
    __tablename__ = "certificates"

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

    certificate_id = Column(
        String(100),
        unique=True,
        nullable=False
    )

    issued_date = Column(Date, nullable=False)

    expiry_date = Column(Date, nullable=False)

    employee = relationship(
        "User",
        back_populates="certificates"
    )

    training = relationship(
        "Training",
        back_populates="certificates"
    )