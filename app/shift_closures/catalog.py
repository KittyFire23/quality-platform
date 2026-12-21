
# INFORME DE CIERRE DE AUDITORÍA POR TURNO
# Catálogo basado en el formulario original.
# Estructura preparada para futuras configuraciones administrativas.

# ============================================================
# DATOS GENERALES
# ============================================================

AUDITORES = [
    "CHULIAN PABLO",
    "CORREA WALTER",
    "ENCINA DIEGO",
    "GAMEN FERNANDO",
    "LLACOMOTTI NICOLAS",
    "LUNA RUBÉN",
    "NATALE CRISTIAN",
    "NUÑEZ DIEGO",
    "OVEJERO WALTER",
    "PRINCIPE ANIBAL",
    "SIKORA DAVID",
    "VALENZUELA VICTOR",
    "VELAZQUEZ WALTER",
]

TURNOS = ["T1", "T2", "T3"]

SECTORES = ["INYECCIÓN", "ARMADO"]

SUPERVISORES_INYECCION = [
    "FATECHE J.",
    "GAMARRA R.",
    "MUÑOZ M.",
    "ZALAZAR O.",
    "OTRO",
]

SUPERVISORES_ARMADO = [
    "BALDOVINO , JORGE LUIS",
    "FERNANDEZ , AGUSTIN SILVESTRE",
    "GEREZ , PABLO ARMANDO",
    "ROSALES , EBER MICHAY",
    "TIRADO , RAMON DARIO",
    "OTRO",
]


# ============================================================
# OPCIONES DE AUTOCONTROLES
# ============================================================

# Opciones compartidas por las preguntas de autocontrol 6 a 10.
AUTOCONTROL_GENERAL = [
    "SECTOR SIN PRODUCIR",
    "ACEBO JUAN",
    "AMARAL JONATAN",
    "DENIS ADRIAN",
    "FALON JAVIER",
    "FLORES LUIS",
    "FRETES GUSTAVO",
    "GOMEZ DANIEL",
    "JOFRE HORACIO",
    "MAMANI ALBERTO",
    "MARGARITA DIEGO",
    "MEDINA SANTIAGO",
    "OLIVERA WALTER",
    "ORELLANA CRISTIAN",
    "ORELLANA MARIANO",
    "PROSTMAN GASTÓN",
    "QUINTANA SERGIO",
    "QUINTEROS ARIEL",
    "RIVEROS JULIO",
    "ROMERO MIGUEL",
    "SOLIS CRISTIAN",
    "SUAREZ OMAR",
    "VEGA HERNAN",
    "OTRO",
]

AUTOCONTROL_EXTRUSION = [
    "SECTOR SIN PRODUCIR",
    "FALCON , GLADYS ANDREA",
    "GODOY , ERNESTO NICOLAS",
    "PORTO , AGUSTIN GABRIEL",
    "RAMOS, FEDERICO",
    "REYNOSO , CRISTIAN EZEQUIEL",
    "VERA , LEONELA DAIANA",
    "OTRO",
]

AUTOCONTROL_LASERADO = [
    "SECTOR SIN PRODUCIR",
    "GOMEZ , DANIEL ANGEL",
    "HEREÑU , HORACIO ABEL",
    "JESSES , LUCIANO GABRIEL",
    "MEDINA , HERNANDO GONZALO",
    "VERON , LUCAS EMANUEL",
    "OTRO",
]

AUTOCONTROL_ESTAMPADO = [
    "SECTOR SIN PRODUCIR",
    "LEGUIZAMON , PEDRO JESUS",
    "RAMOS, FEDERICO",
    "REYNOSO , CRISTIAN EZEQUIEL",
    "VELAZQUEZ , MARCOS NICOLAS",
    "VERON , LUCAS EMANUEL",
    "OTRO",
]

AUTOCONTROL_SLEEVE = [
    "SECTOR SIN PRODUCIR",
    "FALCON , GLADYS ANDREA",
    "HEREÑU , HORACIO ABEL",
    "JESSES , LUCIANO GABRIEL",
    "MEDINA , HERNANDO GONZALO",
    "MUÑOZ LOPEZ, IVANA VERONICA",
    "REYNOSO , CRISTIAN EZEQUIEL",
    "RODRIGUEZ , JONATAN DANIEL",
    "SEGOVIA , MARCELO ALEJANDRO",
    "VELAZQUEZ , MARCOS NICOLAS",
    "VERA , LEONELA DAIANA",
    "VERON , LUCAS EMANUEL",
    "OTRO",
]

AUTOCONTROL_ARANDELA = [
    "SECTOR SIN PRODUCIR",
    "DOMINGUEZ , FRANCISCO ALFREDO",
    "FUENTES , ADRIAN MARCELO",
    "MEDINA , HECTOR LEONARDO",
    "MENDIETA , GASTON MARCELO",
    "REYNOSO , CRISTIAN EZEQUIEL",
    "OTRO",
]

AUTOCONTROL_PREARMADO = [
    "SECTOR SIN PRODUCIR",
    "ARELLANO , ALBERTO ROMAN",
    "DIAZ , MATIAS THOMAS",
    "FIGUEREDO , ESTEBAN ARIEL",
    "GALLARDO , JOSE RENE",
    "LOBOS , JUAN CARLOS",
    "MEONIZ , DIEGO ENRIQUE",
    "PEREZ , RICARDO GABRIEL",
    "PORTO , AGUSTIN GABRIEL",
    "QUIROZ , DIEGO ALEJANDRO",
    "REYNOSO , CRISTIAN EZEQUIEL",
    "RODRIGUEZ , JONATAN DANIEL",
    "RODRIGUEZ , PABLO FABIAN",
    "SEGOVIA , MARCELO ALEJANDRO",
    "ZUCCARELLO , DIEGO FABIAN",
    "OTRO",
]

AUTOCONTROL_VALVULAS = [
    "SECTOR SIN PRODUCIR",
    "FALCON , GLADYS ANDREA",
    "MUÑOZ LOPEZ, IVANA VERONICA",
    "REYNOSO , CRISTIAN EZEQUIEL",
    "RODRIGUEZ , JONATAN DANIEL",
    "VERA , LEONELA DAIANA",
    "OTRO",
]
# MACH / Pulsadores: cualquier operario habilitado de Armado.
AUTOCONTROL_ARMADO_MACH = list(dict.fromkeys(
    AUTOCONTROL_ESTAMPADO
    + AUTOCONTROL_SLEEVE
    + AUTOCONTROL_ARANDELA
    + AUTOCONTROL_PREARMADO
    + AUTOCONTROL_VALVULAS
))
# ============================================================
# PREGUNTAS DE AUTOCONTROL
# ============================================================

PREGUNTAS_AUTOCONTROL = [
    {"id": 6, "texto": "AUTOCONTROL VÁSTAGOS", "opciones": AUTOCONTROL_GENERAL},
    {"id": 7, "texto": "AUTOCONTROL CUERPOS", "opciones": AUTOCONTROL_GENERAL},
    {"id": 8, "texto": "AUTOCONTROL DOMOS/PULSADORES", "opciones": AUTOCONTROL_GENERAL},
    {"id": 9, "texto": "AUTOCONTROL LABRADOR ARMADO", "opciones": AUTOCONTROL_GENERAL},
    {"id": 10, "texto": "AUTOCONTROL KOSMOS ARMADO", "opciones": AUTOCONTROL_GENERAL},
    {"id": 11, "texto": "AUTOCONTROL EXTRUSIÓN", "opciones": AUTOCONTROL_EXTRUSION},
    {"id": 12, "texto": "AUTOCONTROL CUERPOS", "opciones": AUTOCONTROL_LASERADO},
    {"id": 13, "texto": "AUTOCONTROL ESTAMPADO", "opciones": AUTOCONTROL_ESTAMPADO},
    {"id": 14, "texto": "AUTOCONTROL CASQUILLOS CON SLEEVE", "opciones": AUTOCONTROL_SLEEVE},
    {"id": 15, "texto": "AUTOCONTROL CASQUILLOS CON ARANDELA", "opciones": AUTOCONTROL_ARANDELA},
    {"id": 16, "texto": "AUTOCONTROL PREARMADO", "opciones": AUTOCONTROL_PREARMADO},
    {"id": 17, "texto": "AUTOCONTROL ARMADO DE VÁLVULAS", "opciones": AUTOCONTROL_VALVULAS},
    {"id": 18, "texto": "AUTOCONTROL ARMADO DE MACH", "opciones": AUTOCONTROL_ARMADO_MACH},
]

AUTOCONTROLES_INYECCION = [6, 7, 8, 9, 10, 11, 12]
AUTOCONTROLES_ARMADO = [13, 14, 15, 16, 17, 18]


# ============================================================
# MÁQUINAS POR SECTOR
# ============================================================

MAQUINAS_INYECCION = [
    "13", "3", "16", "4", "19", "26", "20", "112", "8", "17",
    "11", "10", "18", "23", "28", "14", "30", "29", "47", "83",
    "84", "87", "99", "89", "90", "78", "120", "68", "72", "36",
]

MAQUINAS_ARMADO = [
    "31", "98", "79", "80", "81", "41", "139", "38", "140",
    "43", "56", "61", "57", "69", "70", "71", "65", "73",
    "51", "52", "53", "54", "Siliconado", "66",
]

# Máquina conocida como no operativa.
# Se conserva en el catálogo porque debe aparecer en los informes.
MAQUINAS_NO_OPERATIVAS = ["139"]


# ============================================================
# VERIFICACIONES Y CONTROLES POR SECTOR
# ============================================================

VERIFICACIONES_INYECCION = [
    "Piezas actuales en sistema vs físicas",
    "ID, etiquetas, máquina, código, patrón de color",
    "Identificación de los materiales en proceso (código y estado)",
    "Autocontrol entrenado",
    "Visual del estado de la máquinas",
    "Visual de la colada",
    "Tono de color",
    "Flujometría",
    "Postcontrol",
    "Peso de la caja auditada",
    "Identificación de la caja auditada",
    "Verificación de la planilla del Autocontrol",
    "Trazabilidad",
    "Dimensional y Ensayos",
]

VERIFICACIONES_ARMADO = [
    "Autocontrol entrenado",
    "Identificación de los materiales en proceso (código y estado)",
    "Visual del estado de la máquina",
    "Visual de la muestras",
    "Dimensional de las muestras",
    "Flujometría",
    "Ensayos",
    "Postcontrol",
    "Peso de la caja auditada",
    "Identificación de la caja/contenedor auditado",
    "Verificación de la planilla del Autocontrol",
    "Trazabilidad",
    "Control de descartes automáticos",
    "No conformidades Incs",
]

OPCIONES_VERIFICACION = ["OK", "NO OK", "N/A"]

HUBO_OBSERVACIONES = [
    "RECHAZADO",
    "RETENIDO",
    "OBSERVADO",
    "NO HUBO",
]

OPCIONES_SI_NO = ["SI", "NO"]


# ============================================================
# ESTADOS DE MÁQUINAS
# ============================================================

ESTADOS_MAQUINAS = [
    "OPERATIVA Y AUDITADA",
    "OPERATIVA NO AUDITADA",
    "MÁQUINA PARADA",
    "SIN PRODUCCIÓN",
    "FUERA DE SERVICIO",
]


# ============================================================
# ÁREAS CONFIGURABLES Y RELACIONES
# Base para el futuro panel de administración.
#
# Cada área puede tener:
# - Un sector.
# - Uno o varios autocontroles.
# - Una o varias máquinas.
#
# Las listas pueden modificarse desde un futuro panel.
# ============================================================

AREAS_CONFIGURABLES = [
    {
        "id": "inyeccion_vastagos",
        "sector": "INYECCIÓN",
        "nombre": "Vástagos",
        "autocontroles": [6],
        "maquinas": [],
    },
    {
        "id": "inyeccion_cuerpos",
        "sector": "INYECCIÓN",
        "nombre": "Cuerpos",
        "autocontroles": [7, 12],
        "maquinas": [],
    },
    {
        "id": "inyeccion_domos",
        "sector": "INYECCIÓN",
        "nombre": "Domos / Pulsadores",
        "autocontroles": [8],
        "maquinas": [],
    },
    {
        "id": "inyeccion_labrador",
        "sector": "INYECCIÓN",
        "nombre": "Labrador armado",
        "autocontroles": [9],
        "maquinas": [],
    },
    {
        "id": "inyeccion_kosmos",
        "sector": "INYECCIÓN",
        "nombre": "Kosmos armado",
        "autocontroles": [10],
        "maquinas": [],
    },
    {
        "id": "inyeccion_extrusion",
        "sector": "INYECCIÓN",
        "nombre": "Extrusión",
        "autocontroles": [11],
        "maquinas": [],
    },
    {
        "id": "armado_estampado",
        "sector": "ARMADO",
        "nombre": "Estampado",
        "autocontroles": [13],
        "maquinas": [],
    },
    {
        "id": "armado_sleeve",
        "sector": "ARMADO",
        "nombre": "Sleeve",
        "autocontroles": [14],
        "maquinas": [],
    },
    {
        "id": "armado_arandela",
        "sector": "ARMADO",
        "nombre": "Casquillos con arandela",
        "autocontroles": [15],
        "maquinas": [],
    },
    {
        "id": "armado_prearmado",
        "sector": "ARMADO",
        "nombre": "Prearmado",
        "autocontroles": [16],
        "maquinas": [],
    },
    {
        "id": "armado_valvulas",
        "sector": "ARMADO",
        "nombre": "Armado de válvulas",
        "autocontroles": [17],
        "maquinas": ["41", "38", "140", "139", "43"],
    },
    {
        "id": "armado_mach",
        "sector": "ARMADO",
        "nombre": "MACH / Pulsadores",
        "autocontroles": [18],
        "maquinas": ["66"],
    },
]


# ============================================================
# CATÁLOGO GENERAL DE LAS 27 PREGUNTAS DEL INFORME
# ============================================================

PREGUNTAS_CIERRE = [
    {"id": 1, "texto": "TURNO", "obligatoria": True},
    {"id": 2, "texto": "AUDITOR", "obligatoria": True},
    {"id": 3, "texto": "SECTOR", "obligatoria": True},
    {"id": 4, "texto": "SUPERVISOR DE INYECCIÓN", "obligatoria": True},
    {"id": 5, "texto": "SUPERVISOR DE ARMADO", "obligatoria": True},
    *[
        {"id": p["id"], "texto": p["texto"], "obligatoria": True}
        for p in PREGUNTAS_AUTOCONTROL
    ],
    {"id": 19, "texto": "MAQUINAS AUDITADAS EN INYECCIÓN", "obligatoria": True},
    {"id": 20, "texto": "MAQUINAS AUDITADAS EN ARMADO", "obligatoria": True},
    {"id": 21, "texto": "VERIFICACIONES Y CONTROLES EN INYECCIÓN", "obligatoria": True},
    {"id": 22, "texto": "VERIFICACIONES Y CONTROLES EN ARMADO", "obligatoria": True},
    {"id": 23, "texto": "Hubo Observaciones o rechazos", "obligatoria": True},
    {"id": 24, "texto": "NÚMEROS DE NO CONFORMIDADES", "obligatoria": False},
    {"id": 25, "texto": "NÚMEROS DE INCS", "obligatoria": False},
    {"id": 26, "texto": "SE REALIZÓ EL FORMATO A4 PARA UN ANÁLISIS POR NC O INC CON RECHAZO?", "obligatoria": True},
    {"id": 27, "texto": "Cargar fotos en caso de traza, cajas sin identificación, visual en alrededores de maquina, etc.", "obligatoria": False},
]

CONCLUSION_TEXTO = (
    "Conclusión (aclarar si se realizaron las 2 auditorías y si no, "
    "colocar que máquinas faltaron auditar, junto con los inconvenientes del turno)"
)
