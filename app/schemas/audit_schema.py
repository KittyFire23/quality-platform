from pydantic import BaseModel
from typing import Optional


class AuditCreate(BaseModel):
    fecha: str
    turno: int
    template_id: int
    sector_id: int
    process_id: int
    auditor_id: Optional[int] = None
    supervisor_id: int
    autocontrol_id: int

    maquinas_auditadas: Optional[str] = None
    numero_control: Optional[str] = None