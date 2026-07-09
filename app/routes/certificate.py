from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.schemas.certificate import CertificateCreate
from app.services.certificate_service import CertificateService
from app.models.certificate import Certificate

router = APIRouter(
    prefix="/certificates",
    tags=["Certificate Management"]
)


@router.post("/")
def create_certificate(
    certificate: CertificateCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    if current_user.role != "Admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin can issue certificates."
        )

    return CertificateService.create_certificate(
        db,
        certificate
    )


@router.get("/")
def get_all_certificates(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # Admin → View all certificates
    if current_user.role == "Admin":
        return CertificateService.get_all_certificates(db)

    # Employee → View only own certificates
    if current_user.role == "Employee":

        certificates = db.query(Certificate).filter(
            Certificate.employee_id == current_user.id
        ).all()

        return {
            "count": len(certificates),
            "data": certificates
        }

    # Trainer → View all certificates
    if current_user.role == "Trainer":
        return CertificateService.get_all_certificates(db)

    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="Access denied."
    )


@router.get("/{certificate_id}")
def get_certificate(
    certificate_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    certificate = CertificateService.get_certificate(
        db,
        certificate_id
    )

    if current_user.role == "Employee":

        if certificate.employee_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can view only your own certificates."
            )

    return certificate