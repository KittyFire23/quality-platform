
from datetime import datetime, timedelta, timezone
import os

import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from sqlalchemy.orm import Session

from app.models.user import User
from database.connection import SessionLocal


password_hash = PasswordHash.recommended()

# Autenticación mediante token Bearer
bearer_scheme = HTTPBearer()

ALGORITHM = "HS256"
TOKEN_EXPIRE_HOURS = 8


def get_secret_key():
    load_dotenv(override=True)

    secret = os.getenv("AUTH_SECRET_KEY")

    if not secret or len(secret) < 64:
        raise RuntimeError(
            "AUTH_SECRET_KEY no está configurada correctamente"
        )

    return secret


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    try:
        return password_hash.verify(password, hashed_password)
    except Exception:
        return False


def create_access_token(user_id: int, rol: str):
    now = datetime.now(timezone.utc)

    payload = {
        "sub": str(user_id),
        "rol": rol,
        "iat": now,
        "exp": now + timedelta(hours=TOKEN_EXPIRE_HOURS)
    }

    return jwt.encode(
        payload,
        get_secret_key(),
        algorithm=ALGORITHM
    )


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    credentials_error = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sesión inválida o vencida",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        token = credentials.credentials

        payload = jwt.decode(
            token,
            get_secret_key(),
            algorithms=[ALGORITHM]
        )

        user_id = int(payload.get("sub"))

    except Exception:
        raise credentials_error

    db: Session = SessionLocal()

    try:
        user = db.query(User).filter(
            User.id == user_id
        ).first()

        if not user or not user.activo:
            raise credentials_error

        return user

    finally:
        db.close()


def require_admin(user: User = Depends(get_current_user)):
    if user.rol.lower() != "administrador":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tenés permisos de administrador"
        )

    return user
