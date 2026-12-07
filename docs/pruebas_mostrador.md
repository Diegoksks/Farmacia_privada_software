# Pruebas de atención en mostrador

El alcance de farmacia privada relaciona ventas (RFP-06), emisión de documentos (RFP-07) y registro y validación de recetas (RFP-09). En la simulación, la caja solicita la receta al seleccionar un medicamento que la requiere y genera el documento de venta al finalizar el cobro.

## Protocolo reproducible

Desde la carpeta que contiene `manage.py`, con el entorno del proyecto activo:

```powershell
python manage.py test apps.ventas.tests.TestVenta.test_caja_venta_libre_emite_boleta_sin_pedir_receta apps.ventas.tests.TestVenta.test_receta_aparece_en_carrito_y_se_cobra --verbosity 2
```

Las pruebas crean un cajero, una caja abierta, un cliente y lotes en vitrina en una base de pruebas. El segundo método encadena las etapas de una misma atención.

| Caso | Acción | Resultado que comprueba la prueba |
|---|---|---|
| Venta libre | Ingresar el código de barras y cobrar en efectivo. | El producto aparece en el carrito, la sección de receta permanece oculta y se genera una boleta. |
| Medicamento con receta | Seleccionar por código un producto de receta simple. | Caja pide la receta y el carrito permanece vacío. |
| Medicamento distinto | Presentar una receta con dos medicamentos e intentar agregar la línea del otro. | El servidor rechaza la línea y conserva el carrito vacío. Al buscar por folio, RUT o nombre, el selector ofrece solo la línea del producto elegido. |
| Entrega parcial | Con 5 unidades en vitrina y 3 prescritas, agregar 2 y cobrar. | Saldo de receta de 1, stock de 3, dispensación de 2 y detalle de venta vinculado a la línea correcta. |

## Demostración en clase

**Resultado de la ejecución del 7 de diciembre de 2026.** La suite de Django ejecutó 47 pruebas en 62,172 segundos. Todas pasaron, incluidas las comprobaciones de los cuatro casos anteriores. Las solicitudes de caja se probaron con el cliente de pruebas de Django. El lector físico y la interacción visual en navegador quedan para la demostración manual.

Abrir caja y repetir primero la venta libre. Luego elegir un medicamento con receta y stock vigente en vitrina. Buscar el folio del documento presentado o registrarlo con un usuario autorizado. Tras cobrar, mostrar el detalle de venta, la dispensación y el saldo restante. Usar datos ficticios para las capturas.
