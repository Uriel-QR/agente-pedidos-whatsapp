| Herramienta | Tipo | Nivel | Argumentos | Para qué sirve |
|---|---|---|---|---|
| listar_pedidos_abiertos | librería | 1 | — | Lista los pedidos abiertos del restaurante (id, asunto y cliente). Úsa |
| leer_pedido | librería | 1 | pedido_id | Lee el detalle completo de UN pedido por su id (por ejemplo P-101). |
| consultar_cliente | librería | 1 | cliente_id | Consulta la ficha de un cliente registrado por su id (por ejemplo C-01 |
| consultar_menu | librería | 1 | — | Consulta el menú del restaurante con precios en pesos mexicanos (MXN)  |
| confirmar_pedido_cocina | librería | 2 | pedido_id, resumen_orden | Marca un pedido como confirmado y lo envía a la cola de cocina. |
| enviar_comprobante_correo | librería | 3 | destinatario, asunto, cuerpo | Envía el comprobante de pedido confirmado al correo del cliente (simul |
| estimar_prioridad_pedido | propia | 1 | pedido_id | Estima la prioridad de preparación en cocina (alta o media) de un pedi |
| consultar_clima_entrega | API | 1 | ciudad | Consulta el clima actual (temperatura y viento) para evaluar tiempos d |
| buscar_documentacion | MCP | 1 | consulta | Busca en la documentación oficial (servidor MCP en línea) guías técnic |