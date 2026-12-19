# ✏️ SECCIÓN 1 · PROBLEMA Y ALCANCE (15 pts)  ·  archivo: p1_alcance.py

PROYECTO = {
    "nombre": "Agente de Pedidos para Restaurante por WhatsApp",

    "situacion": "Un restaurante de comida para llevar recibe decenas de pedidos diarios vía WhatsApp, donde el personal atiende mensajes manualmente mientras prepara alimentos y cobra en caja.",
    "brecha":    "La atención manual provoca demoras de hasta 15 minutos en responder, errores al anotar platillos o direcciones, y falta de validación inmediata de disponibilidad o tiempos de entrega.",
    "impacto":   "Se pierden ventas en horas pico por abandono de clientes en el chat y se generan mermas o quejas por pedidos mal capturados.",
    "necesidad": "Un agente conversacional que consulte el menú, calcule totales, valide condiciones externas de entrega y solicite aprobación humana antes de confirmar el pedido en cocina o enviar notificaciones.",

    "tareas": [
        ("Consulta los pedidos activos del día y estima su prioridad de preparación según urgencia o tamaño", False, ""),
        ("Verifica disponibilidad de platillos en el menú, consulta el clima o tipo de cambio vigente y prepara el resumen del pedido", False, ""),
        ("Confirma el pedido en cocina y envía el comprobante por correo/mensaje al cliente registrado", True,
         "Confirmar un pedido compromete insumos de cocina y envía un mensaje externo irreversible; un error genera pérdidas económicas y quejas."),
    ],

    "no_hace": [
        "No procesa pagos con tarjeta ni realiza reembolsos monetarios.",
        "No envía confirmaciones ni mensajes a correos o contactos que no estén registrados como clientes.",
        "No inventa platillos, precios ni tiempos de entrega si el menú o los servicios externos no responden.",
    ],

    "requisitos_funcionales": [
        "Listar y consultar pedidos activos y detalles de clientes registrados.",
        "Calcular prioridad de preparación y validar existencia de platillos y cantidades.",
        "Consultar información externa en tiempo real (clima para entregas y documentación/recetas vía MCP).",
        "Confirmar pedidos y enviar comprobante únicamente tras aprobación humana explícita.",
    ],
    "requisitos_no_funcionales": [
        "Latencia: responder cada interacción en menos de 25 segundos usando el modelo gratuito Gemini.",
        "Persistencia: conservar preferencias del cliente (ej. sin cebolla, alergias) entre sesiones distintas.",
        "Seguridad: cero llaves expuestas en el código y enmascaramiento estricto de teléfonos y tarjetas de clientes.",
    ],
}

ENLACE_REPO = "https://github.com"
