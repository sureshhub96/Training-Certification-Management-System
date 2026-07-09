from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.training import Training
from app.models.enrollment import Enrollment


class ReportService:

    @staticmethod
    def completed_trainings_by_employee(
        db: Session,
        employee_id: int
    ):

        trainings = (
            db.query(Enrollment)
            .join(
                Training,
                Enrollment.training_id == Training.id
            )
            .filter(
                Enrollment.employee_id == employee_id,
                Enrollment.completion_status == "Completed"
            )
            .all()
        )

        return {
            "employee_id": employee_id,
            "completed_trainings": trainings,
            "count": len(trainings)
        }

    @staticmethod
    def search_by_technology(
        db: Session,
        technology: str
    ):

        trainings = (
            db.query(Training)
            .filter(
                Training.technology.ilike(f"%{technology}%")
            )
            .all()
        )

        return {
            "technology": technology,
            "count": len(trainings),
            "data": trainings
        }

    @staticmethod
    def filter_by_status(
        db: Session,
        status: str
    ):

        trainings = (
            db.query(Training)
            .filter(
                Training.status == status
            )
            .all()
        )

        return {
            "status": status,
            "count": len(trainings),
            "data": trainings
        }

    @staticmethod
    def paginate_trainings(
        db: Session,
        page: int,
        limit: int
    ):

        if page < 1 or limit < 1:
            raise HTTPException(
                status_code=400,
                detail="Page and limit must be greater than zero."
            )

        offset = (page - 1) * limit

        trainings = (
            db.query(Training)
            .offset(offset)
            .limit(limit)
            .all()
        )

        total = db.query(Training).count()

        return {
            "page": page,
            "limit": limit,
            "total_records": total,
            "data": trainings
        }