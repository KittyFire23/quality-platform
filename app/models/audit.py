from sqlalchemy import Column, Integer, String, Date, Time
from app.models.user import Base


class Audit(Base):

    __tablename__ = "audits"

    id = Column(Integer, primary_key=True, index=True)

    fecha = Column(Date, nullable=False)

    hora_inicio = Column(Time, nullable=True)
    hora_fin = Column(Time, nullable=True)

    template_id = Column(Integer, nullable=False)

    sector_id = Column(Integer, nullable=False)

    process_id = Column(Integer, nullable=False)

    auditor_id = Column(Integer, nullable=False)

    supervisor_id = Column(Integer, nullable=False)

    autocontrol_id = Column(Integer, nullable=False)

    numero_control = Column(String(50), nullable=True)

    maquinas_auditadas = Column(String(255), nullable=True)

    turno = Column(Integer, nullable=False)