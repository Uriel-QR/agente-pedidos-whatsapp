| Riesgo | Probabilidad | Impacto | Control / Prevención | Riesgo Residual |
|---|---|---|---|---|
| Inyección de prompt indirecta en el texto de un pedido | Media | Alto | filtro_entrada() + lista blanca de correos en decidir() + redacción previa con redactar(). | Bajo: aunque el modelo lea instrucciones maliciosas, el código bloquea cualquier correo externo. |
| Exposición de datos sensibles (teléfonos o tarjetas de clientes) | Media | Alto | Enmascarado automático mediante expresiones regulares en redactar() antes de pasar contexto al LLM. | Muy bajo: el modelo nunca recibe los dígitos completos de tarjetas ni teléfonos. |
| Confirmación errónea de pedidos en cocina (merma de insumos) | Media | Medio | Interrupción obligatoria (aprobar) en decidir() para confirmar_pedido_cocina y validación de ID. | Bajo: ningún pedido entra a cocina sin confirmación explícita del operador humano. |

Aprendizajes:
- Los controles críticos (lista blanca, límites de llamadas y enmascarado de PII) deben vivir en código determinista fuera del prompt, porque el modelo puede ser manipulado por texto malicioso en los pedidos.
- La separación entre herramientas de consulta (tier 1) y acciones irreversibles con aprobación humana (tiers 2 y 3) permite automatizar la atención sin arriesgar insumos de cocina ni privacidad.