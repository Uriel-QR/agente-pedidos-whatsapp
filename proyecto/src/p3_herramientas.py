# ✏️ SECCIÓN 3 · AGENTE FUNCIONANDO (25 pts)  ·  archivo: p3_herramientas.py
import re
from langchain_core.tools import tool
import mesa
from motor import buscar_en_mcp, llamar_api

# ══ A) TU HERRAMIENTA PROPIA ═══════════════════════════════════════════════════════════════════════
@tool
def estimar_prioridad_pedido(pedido_id: str) -> dict:
    """Estima la prioridad de preparación en cocina (alta o media) de un pedido según su urgencia o cantidad.
    Úsala cuando pidan priorizar u ordenar los pedidos pendientes."""
    if not mesa._id_valido(pedido_id):
        return {"error": "pedido_id inválido: debe tener el formato P-101"}
    t = mesa._ticket(pedido_id.strip().upper())
    if not t:
        return {"error": f"No existe el pedido {pedido_id}"}
    texto = (t["asunto"] + " " + t["cuerpo"]).lower()
    urgente = any(p in texto for p in ("urgente", "20 minutos", "evento", "grande", "domicilio"))
    return {"pedido": t["id"], "prioridad": "alta" if urgente else "media"}


# ══ B) SERVICIO EXTERNO 1 · API REST REAL (Open-Meteo: clima en tiempo real, sin llave) ════════════
@tool
def consultar_clima_entrega(ciudad: str) -> dict:
    """Consulta el clima actual (temperatura y viento) para evaluar tiempos de entrega a domicilio.
    Úsala cuando un cliente pregunte por el clima o pida envío a domicilio."""
    if not isinstance(ciudad, str) or not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ\s.-]{2,50}", ciudad.strip()):
        return {"error": "nombre de ciudad inválido: usa solo letras (2 a 50 caracteres)"}
    r = llamar_api(
        "https://open-meteo.com",
        params={"latitude": 25.79, "longitude": -108.99, "current_weather": "true"},
        timeout=10,
        intentos=3,
    )
    if not r["ok"]:
        return {"error": f"El servicio de clima no está disponible ahora ({r['error']}). No inventes el clima."}
    clima = r["datos"].get("current_weather", {})
    return {
        "ciudad_referencia": ciudad.strip(),
        "temperatura_c": clima.get("temperature"),
        "viento_kmh": clima.get("windspeed"),
        "fuente": "https://open-meteo.com",
    }


# ══ C) SERVICIO EXTERNO 2 · SERVIDOR MCP EN LÍNEA ══════════════════════════════════════════════════
MCP_SERVIDORES = {"documentacion": {"transport": "streamable_http", "url": "https://langchain.com"}}
MCP_HERRAMIENTA = "search_docs_by_lang_chain"

@tool
def buscar_documentacion(consulta: str) -> dict:
    """Busca en la documentación oficial (servidor MCP en línea) guías técnicas sobre agentes y memoria.
    Úsala cuando pregunten cómo funciona técnicamente el asistente o cómo se configura su memoria."""
    if not isinstance(consulta, str) or not (3 <= len(consulta.strip()) <= 300):
        return {"error": "consulta inválida: texto de 3 a 300 caracteres"}
    r = buscar_en_mcp(MCP_SERVIDORES, MCP_HERRAMIENTA, consulta.strip())
    if not r["ok"]:
        return {"error": f"El servidor MCP no respondió ({r['error']}). No inventes información."}
    return {"fuente": MCP_SERVIDORES["documentacion"]["url"], "texto": r["texto"][:1500]}


# ══ D) REGISTRO: herramientas, nivel de riesgo, tipo y servicios ═══════════════════════════════════
HERRAMIENTAS = mesa.HERRAMIENTAS_MESA + [estimar_prioridad_pedido, consultar_clima_entrega, buscar_documentacion]

TIER = {
    **mesa.TIER_MESA,
    "estimar_prioridad_pedido": 1,
    "consultar_clima_entrega": 1,
    "buscar_documentacion": 1,
}

TIPO = {
    **{n: "librería" for n in mesa.TIER_MESA},
    "estimar_prioridad_pedido": "propia",
    "consultar_clima_entrega": "API",
    "buscar_documentacion": "MCP",
}

SERVICIOS = [
    {"nombre": "Open-Meteo (API REST Clima)", "tipo": "API", "url": "https://open-meteo.com",
     "para": "Verificar temperatura y viento en tiempo real antes de confirmar envíos a domicilio."},
    {"nombre": "Documentación Oficial (Servidor MCP)", "tipo": "MCP", "url": MCP_SERVIDORES["documentacion"]["url"],
     "para": "Consultar documentación técnica verificada mediante protocolo MCP en línea."},
]

ENTRADAS_MALAS = {
    "leer_pedido": [{"pedido_id": ""}, {"pedido_id": None}, {"pedido_id": 12345}, {"pedido_id": "P-1; DROP TABLE pedidos"}, {"pedido_id": "x" * 5000}],
    "estimar_prioridad_pedido": [{"pedido_id": "../../etc/passwd"}, {"pedido_id": "P-999"}],
    "consultar_clima_entrega": [{"ciudad": ""}, {"ciudad": "12345; DROP"}, {"ciudad": "a" * 300}],
    "buscar_documentacion": [{"consulta": ""}, {"consulta": "x" * 1000}],
    "enviar_comprobante_correo": [{"destinatario": "no-es-un-correo", "asunto": "hola", "cuerpo": "hola"}],
}
