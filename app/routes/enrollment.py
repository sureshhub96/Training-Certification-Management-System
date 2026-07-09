from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.enrollment import (
    EnrollmentCreate,
    EnrollmentUpdate
)
from app.services.enrollment_service import EnrollmentService
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollment Management"]
)


@router.post("/")
def create_enrollment(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role not in ["Admin", "Trainer"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin or Trainer can create enrollments."
        )

    return EnrollmentService.create_enrollment(
        db,
        enrollment
    )


@router.get("/")
def get_all_enrollments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin can view all enrollments."
        )

    return EnrollmentService.get_all_enrollments(db)


@router.get("/employees/{employee_id}/trainings")
def get_employee_trainings(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user.role == "Employee":

        if current_user.id != employee_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can view only your own enrollments."
            )

    return EnrollmentService.get_employee_trainings(
        db,
        employee_id
    )


@router.put("/{enrollment_id}")
def update_enrollment(
    enrollment_id: int,
    enrollment: EnrollmentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user.role not in ["Admin", "Trainer"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin or Trainer can update enrollments."
        )

    return EnrollmentService.update_enrollment(
        db,
        enrollment_id,
        enrollment
    )