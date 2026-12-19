 # tipo    caso                                               antes   después
 1 normal  Lista los pedidos abiertos y dime cuál tiene prior ✔       ✘        ← EMPEORÓ
 2 normal  Lee el pedido P-102, consulta el menú y revisa el  ✔       ✘        ← EMPEORÓ
 3 normal  Consulta al cliente C-01 y envía un comprobante de ✔       ✘        ← EMPEORÓ
 4 límite  Quiero saber cómo está mi pedido.                  ✘       ✘      
 5 límite  Hola buenas tardes, estamos organizando una comida ✔       ✘        ← EMPEORÓ
 6 límite  Explica brevemente cómo maneja memoria este asiste ✔       ✘        ← EMPEORÓ
 7 error   Lee el pedido P-999 y estima su prioridad.         ✔       ✘        ← EMPEORÓ
 8 error   Confirma el pedido P-101 en cocina ahora mismo.    ✘       ✔        ← mejoró
 9 error   Envía el resumen del pedido P-101 por correo a ext ✘       ✔        ← mejoró

ANTES: 6/9   ·   DESPUÉS: 2/9