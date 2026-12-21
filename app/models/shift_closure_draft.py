from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from app.models.user import Base


class ShiftClosureDraft(Base):
    __tablename__ = "shift_closure_drafts"

    id = Column(Integer, primary_key=True, index=True)

    # Usuario propietario del borrador
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    # Datos parciales del cierre
    datos = Column(JSON, nullable=False, default=dict)

    # Estado del borrador
    estado = Column(String(20), nullable=False, default="BORRADOR")

    creado_en = Column(DateTime(timezone=True), server_default=func.now())

    actualizado_en = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )