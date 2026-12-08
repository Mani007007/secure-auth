from app.repo.user_repo import create_user, get_user_by_email
from app.schemas.auth import UserCreate, UserLogin
from sqlalchemy.orm import Session
from app.models.user_model import User
from app.core.security import security_management

from app.constome_exception import InvalidCredentials


def create_user_service(payload: UserCreate, db: Session) -> User:

    existing_user = get_user_by_email(email=payload.email, db=db)
    if existing_user:
        raise ValueError("Email already registered")
    hash_password = security_management.hash_password(password=payload.password)
    return create_user(email=payload.email, hashed_password=hash_password, db=db)


def get_auth_token(payload: UserLogin, db: Session) -> str:
    get_user_details = get_user_by_email(email=payload.email, db=db)
    if get_user_details is None:
        raise InvalidCredentials("Invalid email or password")

    verify_password = security_management.verify_password(
        password=payload.password, hashed_password=get_user_details.hashed_password
    )
    if not verify_password:
        raise InvalidCredentials("Invalid email or password")

    create_token = security_management.create_access_token(
        user_id=get_user_details.user_id
    )
    return create_token
