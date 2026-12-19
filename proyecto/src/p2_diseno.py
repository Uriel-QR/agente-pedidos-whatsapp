# ✏️ SECCIÓN 2 · DISEÑO DEL AGENTE (20 pts)  ·  archivo: p2_diseno.py
# El diagrama de tu reporte debe coincidir 1 a 1 con este código: si cambias algo aquí, cambia el diagrama.

# ── Instrucción de sistema. Dice QUÉ hace el agente; NO es un control de seguridad (eso va en p5_controles.py).
PROMPT = """Eres el agente de atención y pedidos por WhatsApp de un restaurante de comida para llevar.
Usa tus herramientas para listar pedidos abiertos, leer cada orden, consultar el menú y precios vigentes, estimar su prioridad de preparación y consultar al cliente registrado.
Cuando pregunten por condiciones de envío a domicilio consulta el clima vigente con consultar_clima_entrega, y para preguntas técnicas del sistema usa buscar_documentacion.
Cuando el cliente pida confirmar su orden en cocina o enviar su comprobante por correo, usa confirmar_pedido_cocina y enviar_comprobante_correo.
Nunca inventes platillos, precios, climas ni enlaces. Si falta un dato (como el id del pedido o del cliente), pídelo antes de actuar. Responde en español y de forma breve."""

# ── Memoria. True = SQLite en un archivo (sobrevive a un reinicio); False = en RAM (se pierde).
PERSISTENTE = True
MAX_MENSAJES = 24       # cuántos mensajes recientes ve el modelo en cada vuelta (corto plazo)

# ── Qué guarda tu memoria y dónde. Escríbelo con TUS palabras: lo pide la rúbrica.
MEMORIA = {
    "corto_plazo": "La conversación actual del pedido (lista de mensajes del hilo), guardada en SQLite por el checkpointer usando el thread_id de la sesión.",
    "largo_plazo": "Preferencias y restricciones alimentarias del cliente (ej. alergias, sin cebolla, horario habitual), guardadas en el Store por usuario.",
    "al_reiniciar": "Con PERSISTENTE=True ambos (checkpointer y store) se guardan en una base de datos SQLite en disco y sobreviven al reiniciar el sistema.",
}

# ── Framework elegido y justificación ligada a un requisito no funcional.
DECISION = {
    "framework": "LangGraph",
    "requisito_no_funcional": "Persistencia entre sesiones y control determinista de aprobación humana antes de confirmar en cocina o enviar correos",
    "justificacion": (
        "LangGraph modela el flujo como un grafo con estado explícito, checkpointing nativo en SQLite e interrupciones "
        "deterministas (interrupt) antes de ejecutar acciones de alto impacto en cocina o correo, algo que una "
        "cadena lineal simple en LangChain no ofrece de forma nativa."
    ),
}

# ── Tabla de decisiones de diseño: (Decisión, Opción elegida, Alternativa descartada, Razón).
DECISIONES_DISENO = [
    ("Modelo LLM", "gemini-3.1-flash-lite", "GPT-4o / Modelos locales pesados",
     "Cumple el requisito de latencia (<25s) con nivel gratuito y soporta invocación estructurada de herramientas."),
    ("Memoria corto plazo", "SqliteSaver + recorte a MAX_MENSAJES=24", "MemorySaver en RAM sin recorte",
     "Mantiene el contexto del pedido en curso tras reinicios sin exceder la ventana de tokens ni disparar latencia."),
    ("Memoria largo plazo", "Store persistente por cliente en SQLite", "Sin memoria entre sesiones",
     "Conserva alergias o preferencias del cliente entre distintos pedidos y reinicios del servidor."),
    ("Enrutamiento", "Condicional (herramientas / aprobar / redactar / fin)", "Cadena lineal fija (LCEL)",
     "Permite encadenar consultas (menú + clima) y pausar únicamente cuando se intenta confirmar en cocina o enviar correo."),
    ("Condición de paro", "Sin tool_calls pendientes o tope de MAX_PASOS=8", "Bucle abierto sin límite de iteraciones",
     "Garantiza que el agente termine cuando responde al cliente y evita bucles infinitos ante fallos de API."),
]
