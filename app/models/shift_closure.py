
from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, JSON, Text
from sqlalchemy.sql import func

from app.models.user import Base


class ShiftClosure(Base):
    __tablename__ = "shift_closures"

    id = Column(Integer, primary_key=True, index=True)

    numero_informe = Column(String(20), unique=True, nullable=True, index=True)

    fecha = Column(Date, nullable=False)
    turno = Column(String(2), nullable=False)

    auditor = Column(String(100), nullable=False)

    sector_id = Column(Integer, nullable=False)
    sector_nombre = Column(String(50), nullable=False)

    supervisor = Column(String(100), nullable=False)

    # Estado general de producción del sector
    estado_produccion = Column(String(50), nullable=True)

    # Personal de autocontrol seleccionado
    autocontroles = Column(JSON, nullable=False)

    # Máquinas que fueron auditadas
    maquinas_auditadas = Column(JSON, nullable=False)

    # Estado individual de cada máquina
    estados_maquinas = Column(JSON, nullable=True)

    # Resultados OK / NO OK / N/A
    verificaciones = Column(JSON, nullable=False)

    # Observaciones asociadas a cada verificación
    observaciones_verificaciones = Column(JSON, nullable=True)

    # Resultado general del cierre
    hubo_observaciones = Column(String(30), nullable=False)

    numeros_nc = Column(Text, nullable=True)
    numeros_inc = Column(Text, nullable=True)

    formato_a4 = Column(Boolean, nullable=False)

    # Referencias a fotografías y evidencias
    fotos = Column(JSON, nullable=True)

    conclusion = Column(Text, nullable=True)

    creado_en = Column(DateTime(timezone=True), server_default=func.now())
