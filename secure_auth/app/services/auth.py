from app.repo.user_repo import create_user
from app.schemas.auth import UserCreate
from sqlalchemy.orm import Session
from app.models.user_model import User


def create_user_service(payload: UserCreate, db: Session) -> User:
    return create_user(payload, db)
