from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.user_model import User
from app.schemas.auth import UserCreate

from fastapi import Depends


def get_current_user(user_id: str, db: Session) -> User:

    get_user = select(User).where(User.user_id == user_id)
    return db.scalar(get_user)


def create_user(payload: UserCreate, db: Session):
    user = User(**payload.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
