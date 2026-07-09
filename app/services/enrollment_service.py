from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.training import Training
from app.models.enrollment import Enrollment
from app.schemas.enrollment import EnrollmentCreate, EnrollmentUpdate
from app.logger import logger


class EnrollmentService:

    @staticmethod
    def create_enrollment(db: Session, enrollment: EnrollmentCreate):

        # Check Employee
        employee = db.query(User).filter(
            User.id == enrollment.employee_id
        ).first()

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found."
            )

        if employee.role != "Employee":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Selected user is not an employee."
            )

        # Check Training
        training = db.query(Training).filter(
            Training.id == enrollment.training_id
        ).first()

        if not training:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Training not found."
            )

        # Prevent duplicate enrollment
        existing = db.query(Enrollment).filter(
            Enrollment.employee_id == enrollment.employee_id,
            Enrollment.training_id == enrollment.training_id
        ).first()

        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employee already enrolled in this training."
            )

        new_enrollment = Enrollment(
            employee_id=enrollment.employee_id,
            training_id=enrollment.training_id,
            enrollment_date=enrollment.enrollment_date,
            completion_status=enrollment.completion_status.value
        )

        db.add(new_enrollment)
        db.commit()
        db.refresh(new_enrollment)

        logger.info(
            f"Enrollment Created | Employee: {employee.id} | Training: {training.id}"
        )

        return {
            "message": "Enrollment created successfully.",
            "data": new_enrollment
        }

    @staticmethod
    def get_all_enrollments(db: Session):

        enrollments = (
            db.query(Enrollment)
            .all()
        )

        return {
            "count": len(enrollments),
            "data": enrollments
        }
    
        @staticmethod
        def get_employee_trainings(
        db: Session,
        employee_id: int
    ):

        # Check Employee
          employee = db.query(User).filter(
            User.id == employee_id
        ).first()

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee not found."
            )

        enrollments = (
            db.query(Enrollment)
            .filter(
                Enrollment.employee_id == employee_id
            )
            .all()
        )

        return {
            "employee_id": employee.id,
            "employee_name": employee.name,
            "total_trainings": len(enrollments),
            "data": enrollments
        }

    @staticmethod
    def update_enrollment(
        db: Session,
        enrollment_id: int,
        enrollment_data: EnrollmentUpdate
    ):

        enrollment = (
            db.query(Enrollment)
            .filter(
                Enrollment.id == enrollment_id
            )
            .first()
        )

        if not enrollment:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Enrollment not found."
            )

        # Completed enrollments cannot be modified
        if enrollment.completion_status == "Completed":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Completed enrollments cannot be modified."
            )

        enrollment.completion_status = (
            enrollment_data.completion_status.value
        )

        db.commit()
        db.refresh(enrollment)

        logger.info(
            f"Enrollment Updated | Enrollment ID: {enrollment.id}"
        )

        return {
            "message": "Enrollment updated successfully.",
            "data": enrollment
        }