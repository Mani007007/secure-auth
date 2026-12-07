from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session
import hmac


from app.dependencies.auth import current_user
from app.models.user_model import User
from app.schemas import UserCreate
from app.core.config import settings
from app.core.database import get_db


from app.services.auth import create_user_service

authentication_router = APIRouter()


def check_api_key(api_key: str = Header(...)):
    if not hmac.compare_digest(api_key, settings.API_KEY):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid api key"
        )

    return True


@authentication_router.post("/register")
def create_user(
    request: UserCreate,
    _: bool | None = Depends(check_api_key),
    db: Session = Depends(get_db),
):
    return create_user_service(payload=request, db=db)




# @authentication_router.get("/me")
# def get_profile(user: User = Depends(current_user)):
#     return user
