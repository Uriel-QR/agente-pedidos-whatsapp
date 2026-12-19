| Decisión | Opción elegida | Alternativa | Razón |
|---|---|---|---|
| Modelo LLM | gemini-3.1-flash-lite | GPT-4o / Modelos locales pesados | Cumple el requisito de latencia (<25s) con nivel gratuito y soporta invocación estructurada de herramientas. |
| Memoria corto plazo | SqliteSaver + recorte a MAX_MENSAJES=24 | MemorySaver en RAM sin recorte | Mantiene el contexto del pedido en curso tras reinicios sin exceder la ventana de tokens ni disparar latencia. |
| Memoria largo plazo | Store persistente por cliente en SQLite | Sin memoria entre sesiones | Conserva alergias o preferencias del cliente entre distintos pedidos y reinicios del servidor. |
| Enrutamiento | Condicional (herramientas / aprobar / redactar / fin) | Cadena lineal fija (LCEL) | Permite encadenar consultas (menú + clima) y pausar únicamente cuando se intenta confirmar en cocina o enviar correo. |
| Condición de paro | Sin tool_calls pendientes o tope de MAX_PASOS=8 | Bucle abierto sin límite de iteraciones | Garantiza que el agente termine cuando responde al cliente y evita bucles infinitos ante fallos de API. |