from datetime import date
from pydantic import BaseModel


class CertificateCreate(BaseModel):
    employee_id: int
    training_id: int
    certificate_id: str
    issued_date: date
    expiry_date: date


class CertificateResponse(BaseModel):
    id: int
    employee_id: int
    training_id: int
    certificate_id: str
    issued_date: date
    expiry_date: date

    class Config:
        from_attributes = True