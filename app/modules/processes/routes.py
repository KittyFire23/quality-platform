
from typing import Optional

from fastapi import APIRouter, Depends

from database.connection import SessionLocal
from app.models.process import Process
from app.models.user import User
from app.schemas.process_schema import ProcessCreate
from app.security.auth import get_current_user, require_admin


router = APIRouter()


# ==========================================
# LISTADO DE PROCESOS
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_processes(
    sector_id: Optional[int] = None,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        query = db.query(Process).filter(
            Process.activo == True
        )

        if sector_id is not None:
            query = query.filter(
                Process.sector_id == sector_id
            )

        processes = query.order_by(Process.nombre).all()

        return [
            {
                "id": process.id,
                "nombre": process.nombre,
                "descripcion": process.descripcion,
                "sector_id": process.sector_id,
                "activo": process.activo
            }
            for process in processes
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE PROCESOS
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_process(
    process: ProcessCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        new_process = Process(
            nombre=process.nombre,
            descripcion=process.descripcion,
            sector_id=process.sector_id
        )

        db.add(new_process)
        db.commit()
        db.refresh(new_process)

        return {
            "id": new_process.id,
            "nombre": new_process.nombre,
            "descripcion": new_process.descripcion,
            "sector_id": new_process.sector_id
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
