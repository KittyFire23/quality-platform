
from datetime import datetime

from fastapi import APIRouter, HTTPException, Depends

from database.connection import SessionLocal

from app.models.audit import Audit
from app.models.user import User
from app.schemas.audit_schema import AuditCreate

from app.security.auth import get_current_user


router = APIRouter()


# ==========================================
# LISTADO DE AUDITORÍAS
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_audits(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        audits = db.query(Audit).order_by(
            Audit.id.desc()
        ).all()

        return audits

    finally:
        db.close()


# ==========================================
# CREACIÓN DE AUDITORÍAS
# AUDITORES Y ADMINISTRADORES
# ==========================================

@router.post("/")
def create_audit(
    audit: AuditCreate,
    current_user: User = Depends(get_current_user)
):
    if current_user.rol.lower() not in ("auditor", "administrador"):
        raise HTTPException(
            status_code=403,
            detail="No tenés permisos para crear auditorías"
        )

    db = SessionLocal()

    try:
        new_audit = Audit(
            fecha=datetime.strptime(
                audit.fecha, "%Y-%m-%d"
            ).date(),

            turno=audit.turno,
            template_id=audit.template_id,
            sector_id=audit.sector_id,
            process_id=audit.process_id,
            auditor_id=current_user.id,
            supervisor_id=audit.supervisor_id,
            autocontrol_id=audit.autocontrol_id,
            maquinas_auditadas=audit.maquinas_auditadas,
            numero_control=audit.numero_control
        )

        db.add(new_audit)
        db.commit()
        db.refresh(new_audit)

        return {
            "id": new_audit.id,
            "mensaje": "Auditoría creada correctamente"
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ==========================================
# DETALLE DE AUDITORÍA
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/{audit_id}/detail")
def get_audit_detail(
    audit_id: int,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        audit = (
            db.query(Audit)
            .filter(Audit.id == audit_id)
            .first()
        )

        if not audit:
            raise HTTPException(
                status_code=404,
                detail="Auditoría no encontrada"
            )

        return audit

    finally:
        db.close()
