from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session
import hmac


from app.dependencies.auth import current_user
from app.models.user_model import User
from app.schemas.auth import UserCreate, UserLogin, UserResponse, AuthTokenResponse
from app.core.config import settings
from app.core.database import get_db
from app.constome_exception import InvalidCredentials


from app.services.auth import create_user_service, get_auth_token

authentication_router = APIRouter()


def check_api_key(api_key: str = Header(...)):
    if not hmac.compare_digest(api_key, settings.API_KEY):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid api key"
        )

    return True


@authentication_router.post(
    "/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED
)
def create_user(
    request: UserCreate,
    _: bool | None = Depends(check_api_key),
    db: Session = Depends(get_db),
) -> UserResponse:
    return create_user_service(payload=request, db=db)


@authentication_router.post(
    "/login", response_model=AuthTokenResponse, status_code=status.HTTP_202_ACCEPTED
)
def login(
    payload: UserLogin,
    _: bool | None = Depends(check_api_key),
    db: Session = Depends(get_db),
) -> AuthTokenResponse:
    try:
        token = get_auth_token(payload=payload, db=db)
        return {"token_type": "bearer", "token": token}
    except InvalidCredentials as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc


@authentication_router.get(
    "/me", response_model=UserResponse, status_code=status.HTTP_200_OK
)
def get_profile(user: User = Depends(current_user))->User:
    return user
