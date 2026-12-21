
from pathlib import Path
from uuid import uuid4

from fastapi import (
    APIRouter,
    HTTPException,
    Depends,
    UploadFile,
    File,
    Form
)
from sqlalchemy import desc

from database.connection import SessionLocal

from app.models.user import User
from app.models.shift_closure import ShiftClosure
from app.models.shift_closure_draft import ShiftClosureDraft

from app.schemas.shift_closure_schema import ShiftClosureCreate
from app.security.auth import get_current_user

from app.shift_closures import catalog


router = APIRouter()

# --------------------------------------------------
# ALMACENAMIENTO DE FOTOGRAFÍAS
# --------------------------------------------------

UPLOAD_DIR = Path("uploads") / "shift_closures"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024

ALLOWED_TYPES = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp"
}


# --------------------------------------------------
# SUBIR FOTOS DE UNA VERIFICACIÓN
# --------------------------------------------------

@router.post("/upload-photo")
async def upload_verification_photos(
    pregunta: str = Form(...),
    files: list[UploadFile] = File(...),
    current_user: User = Depends(get_current_user)
):
    pregunta = pregunta.strip()

    if not pregunta:
        raise HTTPException(
            status_code=400,
            detail="Debe indicar la pregunta de verificación."
        )

    if len(files) > 10:
        raise HTTPException(
            status_code=400,
            detail="Se permite subir un máximo de 10 imágenes por pregunta."
        )

    imagenes_guardadas = []

    try:
        for file in files:
            extension = ALLOWED_TYPES.get(file.content_type)

            if not extension:
                raise HTTPException(
                    status_code=400,
                    detail=f"Formato no permitido: {file.filename}. Use JPG, PNG o WEBP."
                )

            contenido = await file.read(MAX_FILE_SIZE + 1)

            if not contenido:
                raise HTTPException(
                    status_code=400,
                    detail=f"El archivo {file.filename} está vacío."
                )

            if len(contenido) > MAX_FILE_SIZE:
                raise HTTPException(
                    status_code=400,
                    detail=f"La imagen {file.filename} supera el límite de 10 MB."
                )

            nombre_archivo = f"{uuid4().hex}{extension}"
            ruta_archivo = UPLOAD_DIR / nombre_archivo

            ruta_archivo.write_bytes(contenido)

            imagenes_guardadas.append({
                "nombre": file.filename,
                "archivo": nombre_archivo,
                "url": f"/uploads/shift_closures/{nombre_archivo}",
                "pregunta": pregunta
            })

        return {
            "mensaje": "Imágenes cargadas correctamente",
            "pregunta": pregunta,
            "fotos": imagenes_guardadas
        }

    except HTTPException:
        for imagen in imagenes_guardadas:
            (UPLOAD_DIR / imagen["archivo"]).unlink(missing_ok=True)
        raise

    except Exception:
        for imagen in imagenes_guardadas:
            (UPLOAD_DIR / imagen["archivo"]).unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="No se pudieron guardar las imágenes."
        )


# --------------------------------------------------
# CATÁLOGO DEL FORMULARIO SEGÚN EL SECTOR
# --------------------------------------------------

@router.get("/catalog/{sector}")
def get_shift_closure_catalog(
    sector: str,
    current_user: User = Depends(get_current_user)
):
    sector_normalizado = sector.strip().upper()

    if sector_normalizado not in catalog.SECTORES:
        raise HTTPException(
            status_code=400,
            detail="Sector inválido. Seleccione INYECCIÓN o ARMADO."
        )

    if sector_normalizado == "INYECCIÓN":
        ids_autocontrol = catalog.AUTOCONTROLES_INYECCION
        supervisores = catalog.SUPERVISORES_INYECCION
        maquinas = catalog.MAQUINAS_INYECCION
        verificaciones = catalog.VERIFICACIONES_INYECCION
    else:
        ids_autocontrol = catalog.AUTOCONTROLES_ARMADO
        supervisores = catalog.SUPERVISORES_ARMADO
        maquinas = catalog.MAQUINAS_ARMADO
        verificaciones = catalog.VERIFICACIONES_ARMADO

    preguntas_autocontrol = [
        pregunta
        for pregunta in catalog.PREGUNTAS_AUTOCONTROL
        if pregunta["id"] in ids_autocontrol
    ]

    areas = [
        area
        for area in catalog.AREAS_CONFIGURABLES
        if area["sector"] == sector_normalizado
    ]

    maquinas_no_operativas = [
        maquina
        for maquina in catalog.MAQUINAS_NO_OPERATIVAS
        if maquina in maquinas
    ]

    return {
        "sector": sector_normalizado,
        "turnos": catalog.TURNOS,
        "auditores": catalog.AUDITORES,
        "supervisores": supervisores,
        "autocontroles": preguntas_autocontrol,
        "areas": areas,
        "maquinas": maquinas,
        "maquinas_no_operativas": maquinas_no_operativas,
        "verificaciones": verificaciones,
        "opciones_verificacion": catalog.OPCIONES_VERIFICACION,
        "estados_produccion": [
            "PRODUCCIÓN NORMAL",
            "PRODUCCIÓN PARCIAL",
            "SECTOR SIN PRODUCIR",
            "DETENIDO POR INCONVENIENTES",
            "PARADA PROGRAMADA"
        ],
        "estados_maquinas": catalog.ESTADOS_MAQUINAS,
        "hubo_observaciones": catalog.HUBO_OBSERVACIONES,
        "opciones_si_no": catalog.OPCIONES_SI_NO,
        "conclusion": catalog.CONCLUSION_TEXTO
    }


# --------------------------------------------------
# LISTAR CIERRES DE TURNO
# --------------------------------------------------

@router.get("/")
def get_shift_closures(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        closures = (
            db.query(ShiftClosure)
            .order_by(desc(ShiftClosure.id))
            .all()
        )

        return closures

    finally:
        db.close()


# --------------------------------------------------
# GUARDAR BORRADOR
# --------------------------------------------------

@router.post("/drafts")
def save_shift_closure_draft(
    datos: dict,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        draft = ShiftClosureDraft(
            user_id=current_user.id,
            datos=datos,
            estado="BORRADOR"
        )

        db.add(draft)
        db.commit()
        db.refresh(draft)

        return {
            "id": draft.id,
            "estado": draft.estado,
            "mensaje": "Borrador guardado correctamente"
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# --------------------------------------------------
# LISTAR BORRADORES DEL USUARIO
# --------------------------------------------------

@router.get("/drafts")
def list_shift_closure_drafts(
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        drafts = (
            db.query(ShiftClosureDraft)
            .filter(ShiftClosureDraft.user_id == current_user.id)
            .filter(ShiftClosureDraft.estado == "BORRADOR")
            .order_by(desc(ShiftClosureDraft.actualizado_en))
            .all()
        )

        return drafts

    finally:
        db.close()


# --------------------------------------------------
# RECUPERAR UN BORRADOR
# --------------------------------------------------

@router.get("/drafts/{draft_id}")
def get_shift_closure_draft(
    draft_id: int,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        draft = (
            db.query(ShiftClosureDraft)
            .filter(
                ShiftClosureDraft.id == draft_id,
                ShiftClosureDraft.user_id == current_user.id
            )
            .first()
        )

        if not draft:
            raise HTTPException(
                status_code=404,
                detail="Borrador no encontrado"
            )

        return draft

    finally:
        db.close()


# --------------------------------------------------
# ACTUALIZAR UN BORRADOR
# --------------------------------------------------

@router.put("/drafts/{draft_id}")
def update_shift_closure_draft(
    draft_id: int,
    datos: dict,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        draft = (
            db.query(ShiftClosureDraft)
            .filter(
                ShiftClosureDraft.id == draft_id,
                ShiftClosureDraft.user_id == current_user.id,
                ShiftClosureDraft.estado == "BORRADOR"
            )
            .first()
        )

        if not draft:
            raise HTTPException(
                status_code=404,
                detail="Borrador no encontrado"
            )

        draft.datos = datos

        db.commit()
        db.refresh(draft)

        return {
            "id": draft.id,
            "mensaje": "Borrador actualizado correctamente"
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# --------------------------------------------------
# CONSULTAR UN CIERRE DEFINITIVO
# --------------------------------------------------

@router.get("/{closure_id}")
def get_shift_closure(
    closure_id: int,
    current_user: User = Depends(get_current_user)
):
    db = SessionLocal()

    try:
        closure = (
            db.query(ShiftClosure)
            .filter(ShiftClosure.id == closure_id)
            .first()
        )

        if not closure:
            raise HTTPException(
                status_code=404,
                detail="Cierre de turno no encontrado"
            )

        return closure

    finally:
        db.close()


# --------------------------------------------------
# CREAR CIERRE DEFINITIVO
# AUDITORES Y ADMINISTRADORES
# --------------------------------------------------

@router.post("/")
def create_shift_closure(
    closure: ShiftClosureCreate,
    current_user: User = Depends(get_current_user)
):
    rol = current_user.rol.strip().lower()

    if rol not in ("auditor", "administrador"):
        raise HTTPException(
            status_code=403,
            detail="No tenés permisos para crear cierres de turno"
        )

    db = SessionLocal()

    try:
        datos_cierre = closure.model_dump()

        if rol == "auditor":
            datos_cierre["auditor"] = current_user.nombre

        new_closure = ShiftClosure(**datos_cierre)

        db.add(new_closure)
        db.flush()

        new_closure.numero_informe = f"CT-{new_closure.id:06d}"

        db.commit()
        db.refresh(new_closure)

        return {
            "id": new_closure.id,
            "numero_informe": new_closure.numero_informe,
            "mensaje": "Cierre de turno creado correctamente"
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
