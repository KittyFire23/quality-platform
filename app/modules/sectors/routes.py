
from fastapi import APIRouter, Depends

from database.connection import SessionLocal
from app.models.sector import Sector
from app.models.user import User
from app.schemas.sector_schema import SectorCreate
from app.security.auth import get_current_user, require_admin


router = APIRouter()


# ==========================================
# LISTADO DE SECTORES
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_sectors(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        sectors = db.query(Sector).all()

        return [
            {
                "id": sector.id,
                "nombre": sector.nombre,
                "activo": sector.activo
            }
            for sector in sectors
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE SECTORES
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_sector(
    sector: SectorCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        new_sector = Sector(
            nombre=sector.nombre
        )

        db.add(new_sector)
        db.commit()
        db.refresh(new_sector)

        return {
            "id": new_sector.id,
            "nombre": new_sector.nombre
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
