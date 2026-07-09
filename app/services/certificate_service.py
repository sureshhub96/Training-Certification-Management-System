from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.certificate import Certificate
from app.models.user import User
from app.models.training import Training
from app.models.enrollment import Enrollment
from app.schemas.certificate import CertificateCreate
from app.logger import logger


class CertificateService:

    @staticmethod
    def create_certificate(
        db: Session,
        certificate: CertificateCreate
    ):

        # Check Employee
        employee = db.query(User).filter(
            User.id == certificate.employee_id
        ).first()

        if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found."
            )

        # Check Training
        training = db.query(Training).filter(
            Training.id == certificate.training_id
        ).first()

        if not training:
            raise HTTPException(
                status_code=404,
                detail="Training not found."
            )

        # Check Enrollment
        enrollment = db.query(Enrollment).filter(
            Enrollment.employee_id == certificate.employee_id,
            Enrollment.training_id == certificate.training_id
        ).first()

        if not enrollment:
            raise HTTPException(
                status_code=404,
                detail="Employee is not enrolled in this training."
            )

        # Allow certificate only for completed training
        if enrollment.completion_status != "Completed":
            raise HTTPException(
                status_code=400,
                detail="Certificate can only be issued for completed training."
            )

        # Unique certificate_id
        existing = db.query(Certificate).filter(
            Certificate.certificate_id == certificate.certificate_id
        ).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Certificate ID already exists."
            )

        new_certificate = Certificate(
            employee_id=certificate.employee_id,
            training_id=certificate.training_id,
            certificate_id=certificate.certificate_id,
            issued_date=certificate.issued_date,
            expiry_date=certificate.expiry_date
        )

        db.add(new_certificate)
        db.commit()
        db.refresh(new_certificate)

        logger.info(
            f"Certificate Issued : {new_certificate.certificate_id}"
        )

        return {
            "message": "Certificate issued successfully.",
            "data": new_certificate
        }

    @staticmethod
    def get_all_certificates(db: Session):

        certificates = db.query(Certificate).all()

        return {
            "count": len(certificates),
            "data": certificates
        }

    @staticmethod
    def get_certificate(
        db: Session,
        certificate_id: str
    ):

        certificate = db.query(Certificate).filter(
            Certificate.certificate_id == certificate_id
        ).first()

        if not certificate:
            raise HTTPException(
                status_code=404,
                detail="Certificate not found."
            )

        return certificate