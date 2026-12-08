from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.user_model import User
from app.schemas.auth import UserCreate

from app.core.security import security_management

from fastapi import Depends


def create_user(email: str, hashed_password: str, db: Session) -> User:
    user = User(email=email, hashed_password=hashed_password)

    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    except Exception:
        db.rollback()
        raise


def get_current_user(user_id: str, db: Session) -> User | None:

    get_user = select(User).where(User.user_id == user_id)
    return db.scalar(get_user)


def get_user_by_email(email: str, db: Session) -> User | None:
    stmt = select(User).where(User.email == email)
    return db.scalar(stmt)
