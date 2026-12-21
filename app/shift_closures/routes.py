
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy import desc

from database.connection import SessionLocal

from app.models.user import User
from app.models.shift_closure import ShiftClosure
from app.schemas.shift_closure_schema import ShiftClosureCreate

from app.security.auth import get_current_user

from app.shift_closures import catalog


router = APIRouter()


# --------------------------------------------------
# CATÁLOGO DEL FORMULARIO SEGÚN EL SECTOR
# USUARIOS AUTENTICADOS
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

    # Áreas correspondientes al sector seleccionado.
    areas = [
        area
        for area in catalog.AREAS_CONFIGURABLES
        if area["sector"] == sector_normalizado
    ]

    # Máquinas que tienen un estado inicial especial.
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
# USUARIOS AUTENTICADOS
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
# CONSULTAR UN CIERRE
# USUARIOS AUTENTICADOS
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
# CREAR CIERRE DE TURNO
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

        # El auditor queda vinculado al usuario autenticado.
        # El administrador puede seleccionar un auditor del catálogo.
        if rol == "auditor":
            datos_cierre["auditor"] = current_user.nombre

        new_closure = ShiftClosure(**datos_cierre)

        db.add(new_closure)
        db.flush()

        new_closure.numero_informe = (
            f"CT-{new_closure.id:06d}"
        )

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
