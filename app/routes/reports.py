from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.services.report_service import ReportService

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/completed-trainings/{employee_id}")
def completed_trainings(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user.role == "Employee":

        if current_user.id != employee_id:
            return {
                "message": "Access Denied"
            }

    return ReportService.completed_trainings_by_employee(
        db,
        employee_id
    )


@router.get("/search")
def search_training(
    technology: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return ReportService.search_by_technology(
        db,
        technology
    )


@router.get("/status")
def filter_status(
    status: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return ReportService.filter_by_status(
        db,
        status
    )


@router.get("/trainings")
def pagination(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    return ReportService.paginate_trainings(
        db,
        page,
        limit
    )