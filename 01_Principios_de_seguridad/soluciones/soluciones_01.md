# Tema 01. Soluciones

Las respuestas son modelos. Si la tuya razona igual con otras palabras, está bien.

## Caso 1

Principio: confidencialidad. Falló el manejo de información en papel: no hay regla de imprimir información sensible solo en impresoras con retención (que imprimen cuando la persona llega y pone un código) ni de recogerla de inmediato. Qué haría: impresión retenida o impresora en la oficina de RR. HH., política de escritorio y pantalla limpios, y capacitación corta. Revisar si la planilla necesita imprimirse.

## Caso 2

Principio: disponibilidad. Falló el monitoreo de capacidad y la gestión de registros: nadie vigilaba el espacio ni había rotación de archivos de registro. Qué haría: rotación automática de registros, alerta cuando el disco pase del 80 %, y revisión semanal del estado del servidor, sobre todo antes de fechas de mucha venta.

## Caso 3

Principio: integridad. Falló un control de aplicación de entrada: el sistema no valida que el descuento esté entre 0 y el máximo permitido, y tampoco hay un reporte que muestre el precio final contra el de lista. Qué haría: corregir la validación (un `CHECK (descuento >= 0)` en la base y la regla en el programa), revisar con análisis de datos si ya se usó, y tratarlo como posible fraude si aparece.

## Caso 4

Principios: los tres en riesgo, porque un programa malicioso con permisos de administrador puede leer, cambiar o destruir todo. Falló el mínimo privilegio: la cuenta de uso diario no debe ser de administrador. Qué haría: dos cuentas separadas, una normal para el día a día y otra solo para administrar, con doble factor; aislar el equipo, revisar qué hizo el programa y restaurar si hace falta.

## Caso 5

Principio: disponibilidad (por cuidar la confidencialidad). Falló la gestión de llaves: cifrar sin guardar las llaves de recuperación en un lugar seguro y conocido. Qué haría: guardar las llaves de recuperación en un sistema central o en un sobre sellado en caja fuerte, con registro, y probar una recuperación al implementar el cifrado.

## Caso 6

Principios: trazabilidad y no repudio, y por eso la integridad de la investigación. Falló el control de cuentas nominales. Qué haría: un usuario por persona, anulaciones con aprobación del supervisor y motivo, reporte de anulaciones revisado cada semana.

## Caso 7

Principios: integridad y autenticidad. Alguien suplantó a la empresa o alteró la factura. Puede haber una cuenta de correo comprometida o un dominio parecido. Qué haría: avisar al cliente que no pague a esa cuenta, revisar si alguna cuenta de correo de la empresa tuvo accesos raros, activar doble factor en el correo, y acordar con los clientes que los cambios de cuenta bancaria se confirman por teléfono a un número conocido. Configurar en el dominio los registros de autenticación de correo (SPF, DKIM y DMARC) para que sea más difícil suplantarlo.

## Caso 8

El catálogo es público por diseño: la confidencialidad no importa, y cifrarlo o restringirlo solo estorba a los clientes. Lo que importa es la integridad (que nadie cambie precios en el sitio) y la disponibilidad (que el sitio esté arriba). Hay que proteger quién puede publicar cambios: cuentas con doble factor, aprobación del precio por ventas antes de publicar, y un respaldo del sitio.

## Caso 9

1. Prevención: actualizaciones al día, doble factor en accesos remotos, filtro de correo y capacitación contra phishing.
2. Mínimo privilegio: usuarios sin permisos de administrador, carpetas compartidas con permisos mínimos, para que un equipo infectado no pueda cifrar todo.
3. Detección: antivirus con alertas centralizadas y alguien que las mire.
4. Recuperación: respaldos diarios con una copia desconectada o en la nube con versiones que el ransomware no pueda borrar, y restauración probada en menos de un día.

## Caso 10

| Rol | `empleados` | `planilla` | Por qué |
|---|---|---|---|
| RR. HH. | Leer y modificar | Leer y modificar | Administra al personal y prepara la planilla |
| Contabilidad | Leer columnas necesarias | Leer | Registra el gasto y paga |
| Gerencia General | Leer | Leer | Supervisa |
| Jefes de área | Leer solo su gente, sin salario | Ninguna | Necesitan saber quién está en su equipo, no cuánto gana |
| Vendedores y bodega | Ninguna (o solo nombre para mostrar quién atendió) | Ninguna | No lo necesitan |
| TI | Administrar la base, sin uso del contenido; sus accesos se registran | Igual | Mantiene el sistema, no lo usa para el negocio |

En una base real esto se implementa con vistas y permisos por rol, como las vistas del tema 09 del curso de SQL.
