from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.training import TrainingCreate, TrainingUpdate
from app.services.training_service import TrainingService
from app.dependencies import trainer_required

router = APIRouter(
    prefix="/trainings",
    tags=["Training Management"]
)


@router.post("/")
def create_training(
    training: TrainingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(trainer_required)
):
    return TrainingService.create_training(db, training)


@router.get("/")
def get_all_trainings(
    db: Session = Depends(get_db),
    current_user=Depends(trainer_required)
):
    return TrainingService.get_all_trainings(db)


@router.get("/{training_id}")
def get_training(
    training_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(trainer_required)
):
    return TrainingService.get_training(
        db,
        training_id
    )


@router.put("/{training_id}")
def update_training(
    training_id: int,
    training: TrainingUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(trainer_required)
):
    return TrainingService.update_training(
        db,
        training_id,
        training
    )


@router.delete("/{training_id}")
def delete_training(
    training_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(trainer_required)
):
    return TrainingService.delete_training(
        db,
        training_id
    )