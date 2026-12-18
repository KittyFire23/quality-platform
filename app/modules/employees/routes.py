
from fastapi import APIRouter, Depends

from database.connection import SessionLocal
from app.models.employee import Employee
from app.models.user import User
from app.schemas.employee_schema import EmployeeCreate
from app.security.auth import get_current_user, require_admin


router = APIRouter()


# ==========================================
# LISTADO DE EMPLEADOS
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_employees(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        employees = db.query(Employee).all()

        return [
            {
                "id": employee.id,
                "nombre": employee.nombre,
                "puesto": employee.puesto,
                "activo": employee.activo
            }
            for employee in employees
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE EMPLEADOS
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_employee(
    employee: EmployeeCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        new_employee = Employee(
            nombre=employee.nombre,
            puesto=employee.puesto,
            sector_id=employee.sector_id
        )

        db.add(new_employee)
        db.commit()
        db.refresh(new_employee)

        return {
            "id": new_employee.id,
            "nombre": new_employee.nombre,
            "puesto": new_employee.puesto,
            "sector_id": new_employee.sector_id
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
