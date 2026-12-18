
from datetime import date
from typing import Optional, Any

from pydantic import BaseModel, Field, model_validator


class ShiftClosureCreate(BaseModel):
    fecha: date
    turno: str
    auditor: str

    sector_id: int
    sector_nombre: str
    supervisor: str

    # Estado general de producción
    estado_produccion: Optional[str] = None

    # Personal de autocontrol
    autocontroles: dict[str, str] = Field(default_factory=dict)

    # Máquinas auditadas
    maquinas_auditadas: list[str] = Field(default_factory=list)

    # Estado individual de las máquinas
    estados_maquinas: dict[str, str] = Field(default_factory=dict)

    # Resultados de las verificaciones
    verificaciones: dict[str, str] = Field(default_factory=dict)

    # Observaciones correspondientes a cada verificación
    observaciones_verificaciones: dict[str, str] = Field(default_factory=dict)

    hubo_observaciones: str

    numeros_nc: Optional[str] = None
    numeros_inc: Optional[str] = None

    formato_a4: bool

    fotos: list[Any] = Field(default_factory=list)
    conclusion: Optional[str] = None

    @model_validator(mode="after")
    def validar_observaciones_nok(self):

        for verificacion, resultado in self.verificaciones.items():

            if resultado.strip().upper() == "NO OK":

                observacion = self.observaciones_verificaciones.get(
                    verificacion, ""
                )

                if not observacion or not observacion.strip():
                    raise ValueError(
                        f"La verificación '{verificacion}' está marcada "
                        "como NO OK y requiere una observación."
                    )

        return self
