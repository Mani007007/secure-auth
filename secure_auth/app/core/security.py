from pwdlib import PasswordHash
import jwt
import time
from app.core.config import settings


class PasswordManagement:
    password_hasher = PasswordHash.recommended()

    def hash_password(self, password: str) -> str:
        if not password:
            raise ValueError("Password cannot be empty")
        return self.password_hasher.hash(password)

    def verify_password(self, password: str, hashed_password: str) -> bool:
        if not all([password, hashed_password]):
            return False
        return self.password_hasher.verify(password=password, hash=hashed_password)


class TokenManagement(PasswordManagement):

    def create_access_token(self, user_id: str) -> str:
        issued_at = int(time.time())
        payload = {
            "iat": issued_at,
            "exp": issued_at + (settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60),
            "sub": user_id,
        }
        return jwt.encode(
            key=settings.JWT_SECRET_KEY,
            algorithm=settings.JWT_ALGORITHM,
            payload=payload,
        )

    def verify_token(self, token: str) -> dict:
        try:
            return jwt.decode(
                jwt=token,
                key=settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM],
            )
        except jwt.InvalidTokenError as exc:
            raise ValueError("Invalid or expired access token") from exc


security_management = TokenManagement()
