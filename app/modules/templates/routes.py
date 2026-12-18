
from fastapi import APIRouter, Depends

from database.connection import SessionLocal
from app.models.template import Template
from app.models.user import User
from app.schemas.template_schema import TemplateCreate
from app.security.auth import get_current_user, require_admin


router = APIRouter()


# ==========================================
# LISTADO DE PLANTILLAS
# USUARIOS AUTENTICADOS
# ==========================================

@router.get("/")
def get_templates(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        templates = db.query(Template).all()

        return [
            {
                "id": template.id,
                "nombre": template.nombre,
                "codigo": template.codigo,
                "activo": template.activo
            }
            for template in templates
        ]

    finally:
        db.close()


# ==========================================
# CREACIÓN DE PLANTILLAS
# SOLO ADMINISTRADORES
# ==========================================

@router.post("/")
def create_template(
    template: TemplateCreate,
    current_admin: User = Depends(require_admin)
):
    db = SessionLocal()

    try:
        new_template = Template(
            nombre=template.nombre,
            codigo=template.codigo
        )

        db.add(new_template)
        db.commit()
        db.refresh(new_template)

        return {
            "id": new_template.id,
            "nombre": new_template.nombre,
            "codigo": new_template.codigo
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
