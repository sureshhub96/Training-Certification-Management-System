from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate
from app.utils.hashing import hash_password, verify_password
from app.utils.jwt import create_access_token
from app.logger import logger


class AuthService:

    @staticmethod
    def register(db: Session, user: UserCreate):

        try:
            print("=" * 50)
            print("REGISTER API CALLED")
            print("=" * 50)

            print("Step 1: Checking existing user...")

            existing_user = (
                db.query(User)
                .filter(User.email == user.email)
                .first()
            )

            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )

            print("✓ Step 2: User does not exist")

            print("Step 3: Hashing password...")

            hashed_password = hash_password(user.password)

            print("✓ Password hashed successfully")

            print("Step 4: Creating user object...")

            new_user = User(
                name=user.name,
                email=user.email,
                password=hashed_password,
                role=user.role,
                is_active=True
            )

            print("✓ User object created")

            print("Step 5: Saving user to database...")

            db.add(new_user)
            db.commit()

            print("✓ Database commit successful")

            db.refresh(new_user)

            print("✓ Database refresh successful")

            logger.info(f"User Registered: {new_user.email}")

            print("REGISTER SUCCESS")
            print("=" * 50)

            return {
                "message": "User Registered Successfully",
                "user": {
                    "id": new_user.id,
                    "name": new_user.name,
                    "email": new_user.email,
                    "role": new_user.role
                }
            }

        except HTTPException:
            raise

        except Exception as e:
            print("=" * 50)
            print("REGISTRATION FAILED")
            print(type(e).__name__)
            print(str(e))
            print("=" * 50)

            logger.exception("Registration failed")

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Registration Error: {str(e)}"
            )

    @staticmethod
    def login(db: Session, email: str, password: str):

        try:

            user = (
                db.query(User)
                .filter(User.email == email)
                .first()
            )

            if not user:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid Email"
                )

            if not verify_password(password, user.password):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid Password"
                )

            token = create_access_token(
                {
                    "sub": user.email,
                    "role": user.role
                }
            )

            logger.info(f"{user.email} Logged In")

            return {
                "access_token": token,
                "token_type": "bearer"
            }

        except HTTPException:
            raise

        except Exception as e:
            logger.exception("Login failed")

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Login Error: {str(e)}"
            )