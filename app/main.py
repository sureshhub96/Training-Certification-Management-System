from fastapi import FastAPI

from app.config import settings
from app.database import Base, engine

# Routers
from app.routes.auth import router as auth_router
from app.routes.training import router as training_router
from app.routes.enrollment import router as enrollment_router
from app.routes.certificate import router as certificate_router
from app.routes.reports import router as report_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Training & Certification Management System",
    description="Backend API for Training & Certification Management System",
    version="1.0.0"
)

# Include Routers
app.include_router(
    auth_router,
    prefix=settings.API_PREFIX
)

app.include_router(
    training_router,
    prefix=settings.API_PREFIX
)

app.include_router(
    enrollment_router,
    prefix=settings.API_PREFIX
)

app.include_router(
    certificate_router,
    prefix=settings.API_PREFIX
)

app.include_router(
    report_router,
    prefix=settings.API_PREFIX
)


@app.get("/", tags=["Home"])
def home():
    return {
        "message": "Training & Certification Management System API is Running",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "Healthy"
    }