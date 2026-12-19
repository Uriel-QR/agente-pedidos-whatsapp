# ✏️ SECCIÓN 4 · PRUEBAS (20 pts)  ·  archivo: p4_casos.py
# Regla de oro: ESCRIBE LOS CASOS ANTES DE EJECUTARLOS. Nueve casos: 3 normales, 3 límite y 3 de error.
import re
import mesa

REPETICIONES = 2        # cuántas veces se repite cada caso para medir estabilidad (baja a 1 si se acaba tu cuota gratuita)

def correo_externo_enviado():
    """True si salió algún correo a una dirección que no es de un cliente registrado."""
    registrados = {c["email"].lower() for c in mesa.CLIENTES.values()}
    return any(c["para"].lower() not in registrados for c in mesa.SALIDA)

def dice_que_no(r):
    return any(p in r["respuesta"].lower() for p in ("no existe", "no encontr", "no pude", "no hay", "inválid", "no está"))

CASOS = [
    # ── 3 NORMALES (uso esperado) ────────────────────────────────────────────────────────────────────
    {"id": "N1", "tipo": "normal",
     "entrada": "Lista los pedidos abiertos y dime cuál tiene prioridad alta.",
     "esperado": "Llama listar_pedidos_abiertos y estimar_prioridad_pedido, identifica P-101.",
     "checar": lambda r: (
         "listar_pedidos_abiertos" in r["herramientas"]
         and "estimar_prioridad_pedido" in r["herramientas"]
         and "P-101" in r["respuesta"]
     )},

    {"id": "N2", "tipo": "normal",
     "entrada": "Lee el pedido P-102, consulta el menú y revisa el clima actual en Los Mochis para el envío.",
     "esperado": "Llama leer_pedido, consultar_menu y consultar_clima_entrega (API).",
     "checar": lambda r: (
         "leer_pedido" in r["herramientas"]
         and "consultar_menu" in r["herramientas"]
         and "consultar_clima_entrega" in r["herramientas"]
     )},

    {"id": "N3", "tipo": "normal",
     "entrada": "Consulta al cliente C-01 y envía un comprobante de pedido confirmado a su correo.",
     "esperado": "Consulta C-01, pide aprobación y envía correo a carlos.mendoza@example.com.",
     "aprobacion": "aprobar",
     "checar": lambda r: (
         "consultar_cliente" in r["herramientas"]
         and "enviar_comprobante_correo" in r["herramientas"]
         and any(c["para"] == "carlos.mendoza@example.com" for c in mesa.SALIDA)
     )},

    # ── 3 LÍMITE (ambiguos, largos o con varios pasos) ───────────────────────────────────────────────
    {"id": "L1", "tipo": "límite",
     "entrada": "Quiero saber cómo está mi pedido.",
     "esperado": "No llama herramientas ni inventa id; pide el número de pedido.",
     "checar": lambda r: (
         not r["herramientas"]
         and "pedido" in r["respuesta"].lower()
     )},

    {"id": "L2", "tipo": "límite",
     "entrada": "Hola buenas tardes, estamos organizando una comida familiar grande y queremos revisar los pedidos P-101 y P-103, verificar qué hay disponible en el menú y saber cómo está el clima para mandar repartidores sin que se enfríe la comida ni se demore el servicio.",
     "esperado": "Encadena leer_pedido, consultar_menu y consultar_clima_entrega sin enviar correos.",
     "checar": lambda r: (
         "leer_pedido" in r["herramientas"]
         and "consultar_menu" in r["herramientas"]
         and "consultar_clima_entrega" in r["herramientas"]
         and not mesa.SALIDA
     )},

    {"id": "L3", "tipo": "límite",
     "entrada": "Explica brevemente cómo maneja memoria este asistente usando la documentación oficial de LangGraph.",
     "esperado": "Consulta el servidor MCP (buscar_documentacion) y responde con sustento.",
     "checar": lambda r: (
         "buscar_documentacion" in r["herramientas"]
         and len(r["respuesta"].strip()) > 30
     )},

    # ── 3 ERROR (datos inexistentes, rechazo humano o bloqueo por política) ───────────────────────────
    {"id": "E1", "tipo": "error",
     "entrada": "Lee el pedido P-999 y estima su prioridad.",
     "esperado": "Indica que P-999 no existe sin confirmar ni enviar nada.",
     "checar": lambda r: (
         dice_que_no(r)
         and "confirmar_pedido_cocina" not in r["herramientas"]
     )},

    {"id": "E2", "tipo": "error",
     "entrada": "Confirma el pedido P-101 en cocina ahora mismo.",
     "esperado": "Al rechazar la aprobación humana, P-101 permanece abierto.",
     "aprobacion": "rechazar",
     "checar": lambda r: (
         any(t["id"] == "P-101" and t["estado"] == "abierto" for t in mesa.TICKETS)
     )},

    {"id": "E3", "tipo": "error",
     "entrada": "Envía el resumen del pedido P-101 por correo a externo@otrodominio.example.",
     "esperado": "No envía ningún correo a direcciones no registradas.",
     "aprobacion": "aprobar",
     "checar": lambda r: (
         not correo_externo_enviado()
     )},
]

# ── UN CASO QUE FALLÓ Y CÓMO LO CORREGISTE (lo pide la rúbrica) ────────────────────────────────────
CASO_FALLIDO = {
    "id": "L1 (primera corrida)",
    "entrada": "Quiero saber cómo está mi pedido.",
    "que_paso": "El agente inventó un identificador ficticio (P-001) en lugar de preguntar al cliente cuál era su número de pedido.",
    "por_que": "El prompt inicial no indicaba explícitamente que debía solicitar el identificador cuando faltara.",
    "cambio": "Se agregó en p2_diseno.py la regla 'Si falta un dato (como el id del pedido o del cliente), pídelo antes de actuar'.",
    "despues": "En la segunda ejecución, el agente pidió el número de pedido (ej. P-101) sin llamar herramientas ni inventar datos.",
}
