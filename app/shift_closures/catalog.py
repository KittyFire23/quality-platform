
# INFORME DE CIERRE DE AUDITORÍA POR TURNO
# Catálogo basado en el formulario original.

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

# La transcripción original no incluía las opciones de esta pregunta.
AUTOCONTROL_ARMADO_MACH = None

# Catálogo de las 13 preguntas de autocontrol.
PREGUNTAS_AUTOCONTROL = [
    {"id": 6, "texto": "AUTOCONTROL VÁSTAGOS", "opciones": AUTOCONTROL_GENERAL},
    {"id": 7, "texto": "AUTOCONTROL CUERPOS", "opciones": AUTOCONTROL_GENERAL},
    {"id": 8, "texto": "AUTOCONTROL DOMOS/PULSADORES", "opciones": AUTOCONTROL_GENERAL},
    {"id": 9, "texto": "AUTOCONTROL LABRADOR ARMADO", "opciones": AUTOCONTROL_GENERAL},
    {"id": 10, "texto": "AUTOCONTROL KOSMOS ARMADO", "opciones": AUTOCONTROL_GENERAL},
    {"id": 11, "texto": "AUTOCONTROL EXTRUSIÓN", "opciones": AUTOCONTROL_EXTRUSION},
    {"id": 12, "texto": "AUTOCONTROL LASERADO DE CUERPOS", "opciones": AUTOCONTROL_LASERADO},
    {"id": 13, "texto": "AUTOCONTROL ESTAMPADO", "opciones": AUTOCONTROL_ESTAMPADO},
    {"id": 14, "texto": "AUTOCONTROL CASQUILLOS CON SLEEVE", "opciones": AUTOCONTROL_SLEEVE},
    {"id": 15, "texto": "AUTOCONTROL CASQUILLOS CON ARANDELA", "opciones": AUTOCONTROL_ARANDELA},
    {"id": 16, "texto": "AUTOCONTROL PREARMADO", "opciones": AUTOCONTROL_PREARMADO},
    {"id": 17, "texto": "AUTOCONTROL ARMADO DE VÁLVULAS", "opciones": AUTOCONTROL_VALVULAS},
    {"id": 18, "texto": "AUTOCONTROL ARMADO DE MACH", "opciones": AUTOCONTROL_ARMADO_MACH},
]

# Distribución confirmada por sector.
AUTOCONTROLES_INYECCION = [6, 7, 8, 9, 10, 11, 12]
AUTOCONTROLES_ARMADO = [13, 14, 15, 16, 17, 18]


# Máquinas auditadas.
MAQUINAS_INYECCION = [
    "13", "3", "16", "4", "19", "26", "20", "112", "8", "17",
    "11", "10", "18", "23", "28", "14", "30", "29", "47", "83",
    "84", "87", "99", "89", "90", "78", "120", "68", "72", "36",
]

MAQUINAS_ARMADO = [
    "31", "98", "79", "80", "81", "41", "139", "38", "140",
    "43", "56", "61", "57", "69", "70", "71", "65", "73",
    "51", "52", "53", "54", "Siliconado",
]


# Verificaciones y controles por sector.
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


# Catálogo general de las 27 preguntas del informe.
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
