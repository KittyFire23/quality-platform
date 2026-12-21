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

    estado_produccion: Optional[str] = None

    autocontroles: dict[str, str] = Field(default_factory=dict)

    maquinas_auditadas: list[str] = Field(default_factory=list)

    estados_maquinas: dict[str, str] = Field(default_factory=dict)

    verificaciones: dict[str, str] = Field(default_factory=dict)

    observaciones_verificaciones: dict[str, str] = Field(
        default_factory=dict
    )

    hubo_observaciones: str

    numeros_nc: Optional[str] = None
    numeros_inc: Optional[str] = None

    formato_a4: bool

    # Fotografías agrupadas por pregunta de verificación.
    fotos: Any = Field(default_factory=dict)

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
                        f"La verificación '{verificacion}' "
                        "está marcada como NO OK y requiere una observación."
                    )

        return self