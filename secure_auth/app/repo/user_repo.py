from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.user_model import User

from fastapi import Depends


def get_current_user(user_id: str, db: Session ) -> User:

    get_user = select(User).where(User.user_id == user_id)
    return db.scalar(get_user)
