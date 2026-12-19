# Agente de Pedidos para Restaurante por WhatsApp

## Problema
Un restaurante de comida para llevar recibe decenas de pedidos diarios vía WhatsApp, donde el personal atiende mensajes manualmente mientras prepara alimentos y cobra en caja. La atención manual provoca demoras de hasta 15 minutos en responder, errores al anotar platillos o direcciones, y falta de validación inmediata de disponibilidad o tiempos de entrega.

## Qué hace el agente
- Consulta los pedidos activos del día y estima su prioridad de preparación según urgencia o tamaño
- Verifica disponibilidad de platillos en el menú, consulta el clima o tipo de cambio vigente y prepara el resumen del pedido
- Confirma el pedido en cocina y envía el comprobante por correo/mensaje al cliente registrado **(requiere aprobación humana)**

## Qué NO hace
- No procesa pagos con tarjeta ni realiza reembolsos monetarios.
- No envía confirmaciones ni mensajes a correos o contactos que no estén registrados como clientes.
- No inventa platillos, precios ni tiempos de entrega si el menú o los servicios externos no responden.

## Instalación (paso a paso)
1. `python -m venv .venv`
2. Activa el entorno: `source .venv/bin/activate` (macOS/Linux) o `.venv\Scripts\activate` (Windows)
3. `pip install -r requirements.txt`
4. Copia `env_example` a `.env` y pega TU llave de Gemini (el archivo `.env` NO se sube: está en `.gitignore`)
5. **Arranque:** `python src/main.py`

## Servicios externos
| Servicio | Tipo | Para qué |
|---|---|---|
| Open-Meteo (API REST Clima) | API | Verificar temperatura y viento en tiempo real antes de confirmar envíos a domicilio. |
| Documentación Oficial (Servidor MCP) | MCP | Consultar documentación técnica verificada mediante protocolo MCP en línea. |

## Modelo y proveedor
Gemini (`gemini-3.1-flash-lite`), nivel gratuito.

## Estructura
`src/` código (p1 a p5 = una sección de la rúbrica cada uno) · `reporte/` evidencia generada · `.gitignore` · `env_example` · `requirements.txt`

## Seguridad
Ninguna llave está en el código: se leen del `.env`. Los datos son sintéticos.
