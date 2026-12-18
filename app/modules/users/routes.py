
from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr

from database.connection import SessionLocal
from app.models.user import User
from app.schemas.user_schema import UserCreate

from app.security.auth import (
    verify_password,
    create_access_token,
    hash_password,
    require_admin
)


router = APIRouter()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ==========================================
# INICIO DE SESIÓN
# ==========================================

@router.post("/login")
def login(data: LoginRequest):
    db = SessionLocal()

    try:
        user = db.query(User).filter(
            User.email == data.email
        ).first()

        if not user or not user.activo:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Correo o contraseña incorrectos"
            )

        if not verify_password(data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Correo o contraseña incorrectos"
            )

        token = create_access_token(user.id, user.rol)

        return {
            "access_token": token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "nombre": user.nombre,
                "email": user.email,
                "rol": user.rol
            }
        }

    finally:
        db.close()


# ==========================================
# LISTADO DE USUARIOS
# SOLO ADMINISTRADORES
# ==========================================

@router.get("/")
def get_users(
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        users = db.query(User).all()

        return [
            {
                "id": user.id,
                "nombre": user.nombre,
                "email": user.email,
                "rol": user.rol,
                "activo": user.activo
            }
            for user in users
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE USUARIOS
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_user(
    user: UserCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        existing_user = db.query(User).filter(
            User.email == user.email
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Ya existe un usuario con ese correo"
            )

        new_user = User(
            nombre=user.nombre,
            email=user.email,
            rol=user.rol,
            password=hash_password(user.password),
            activo=True
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "id": new_user.id,
            "nombre": new_user.nombre,
            "email": new_user.email,
            "rol": new_user.rol,
            "activo": new_user.activo
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
