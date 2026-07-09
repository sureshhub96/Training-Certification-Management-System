from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.training import Training
from app.schemas.training import TrainingCreate, TrainingUpdate
from app.logger import logger


class TrainingService:

    @staticmethod
    def create_training(db: Session, training: TrainingCreate):

        if training.end_date <= training.start_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="End date must be after start date."
            )

        new_training = Training(
            title=training.title,
            trainer_name=training.trainer_name,
            technology=training.technology,
            duration=training.duration,
            start_date=training.start_date,
            end_date=training.end_date,
            status=training.status.value
        )

        db.add(new_training)
        db.commit()
        db.refresh(new_training)

        logger.info(f"Training Created : {new_training.title}")

        return {
            "message": "Training created successfully.",
            "data": new_training
        }

    @staticmethod
    def get_all_trainings(db: Session):

        trainings = db.query(Training).all()

        return trainings

    @staticmethod
    def get_training(db: Session, training_id: int):

        training = db.query(Training).filter(
            Training.id == training_id
        ).first()

        if not training:
            raise HTTPException(
                status_code=404,
                detail="Training not found."
            )

        return training

    @staticmethod
    def update_training(
        db: Session,
        training_id: int,
        training_data: TrainingUpdate
    ):

        training = db.query(Training).filter(
            Training.id == training_id
        ).first()

        if not training:
            raise HTTPException(
                status_code=404,
                detail="Training not found."
            )

        if training.status == "Completed":
            raise HTTPException(
                status_code=400,
                detail="Completed training cannot be modified."
            )

        update_data = training_data.model_dump(exclude_unset=True)

        start_date = update_data.get("start_date", training.start_date)
        end_date = update_data.get("end_date", training.end_date)

        if end_date <= start_date:
            raise HTTPException(
                status_code=400,
                detail="End date must be after start date."
            )

        for key, value in update_data.items():

            if key == "status":
                setattr(training, key, value.value)
            else:
                setattr(training, key, value)

        db.commit()
        db.refresh(training)

        logger.info(f"Training Updated : {training.id}")

        return {
            "message": "Training updated successfully.",
            "data": training
        }

    @staticmethod
    def delete_training(db: Session, training_id: int):

        training = db.query(Training).filter(
            Training.id == training_id
        ).first()

        if not training:
            raise HTTPException(
                status_code=404,
                detail="Training not found."
            )

        db.delete(training)
        db.commit()

        logger.info(f"Training Deleted : {training.id}")

        return {
            "message": "Training deleted successfully."
        }