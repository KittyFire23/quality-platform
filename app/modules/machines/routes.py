
from typing import Optional

from fastapi import APIRouter, Depends

from database.connection import SessionLocal
from app.models.machine import Machine
from app.models.user import User
from app.schemas.machine_schema import MachineCreate
from app.security.auth import get_current_user, require_admin


router = APIRouter()


# ==========================================
# LISTADO DE MÁQUINAS
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_machines(
    process_id: Optional[int] = None,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        query = db.query(Machine).filter(
            Machine.activo == True
        )

        if process_id is not None:
            query = query.filter(
                Machine.process_id == process_id
            )

        machines = query.order_by(Machine.numero).all()

        return [
            {
                "id": machine.id,
                "numero": machine.numero,
                "process_id": machine.process_id,
                "activo": machine.activo
            }
            for machine in machines
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE MÁQUINAS
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_machine(
    machine: MachineCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        new_machine = Machine(
            numero=machine.numero,
            process_id=machine.process_id
        )

        db.add(new_machine)
        db.commit()
        db.refresh(new_machine)

        return {
            "id": new_machine.id,
            "numero": new_machine.numero,
            "process_id": new_machine.process_id
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
