# Tema 02. Soluciones

## Caso 1

Amenaza: smishing. Faltó capacitación y una regla de uso de la tarjeta corporativa (solo para compras de la empresa, con límites y alertas). Ahora: bloquear la tarjeta con el banco, reportar los cargos como fraude, revisar si se usaron los datos en otros lados. Para que no se repita: alertas de cada compra al celular, límites bajos en tarjetas, capacitación con ejemplos de mensajes reales.

## Caso 2

Amenaza: fraude del correo corporativo (suplantación de un ejecutivo). Señales: canal raro (cuenta personal), urgencia, secreto, proveedor nuevo, fuera de horario. Faltó un procedimiento de pagos: todo pago a un proveedor nuevo o fuera de lo normal se confirma por un canal distinto (llamada a la gerente a su número conocido) y requiere dos aprobaciones. Ahora: no pagar, confirmar con la gerente, reportar el correo.

## Caso 3

Amenaza: troyano en un programa pirata, más un riesgo de amenaza interna por error. Faltó una política de software autorizado y que los usuarios no puedan instalar programas (mínimo privilegio). Ahora: aislar las cajas de la red, revisarlas con el antivirus actualizado o reinstalarlas desde cero, cambiar las contraseñas que se usaron en ellas, revisar si salieron datos. Para que no se repita: lista de software permitido, solo TI instala, inventario de software (CIS Control 2).

## Caso 4

Amenaza: ransomware. Fallaron varias capas, y sobre todo la de recuperación: el respaldo estaba conectado y se cifró también. Ahora: desconectar el servidor de la red (no apagar sin pensar, para no perder evidencia), activar la respuesta a incidentes (tema 07), avisar a la gerencia, no pagar sin asesoría, buscar si hay alguna copia fuera del sitio, reportar a las autoridades. Para que no se repita: copia desconectada o en la nube con versiones inmutables, pruebas de restauración, doble factor en accesos remotos, mínimo privilegio, actualizaciones.

## Caso 5

Amenaza: relleno de credenciales. Faltaron contraseñas únicas y doble factor, y una alerta de ingresos fuera de horario. Ahora: bloquear la cuenta, cambiar la contraseña, revisar qué hizo esa sesión (registros), revisar otras cuentas con el mismo problema. Para que no se repita: doble factor, gestor de contraseñas, revisar las contraseñas contra listas de contraseñas filtradas (como pide NIST SP 800 63B), alertas de ingresos inusuales.

## Caso 6

Amenaza: error de configuración (contraseña de fábrica y servicio expuesto). Faltó configuración segura al instalar. Ahora: cambiar las contraseñas, quitar el acceso desde internet, revisar si alguien entró. Para que no se repita: guía de instalación que exija cambiar contraseñas de fábrica, cámaras en una VLAN aparte sin acceso directo desde internet, acceso remoto solo por VPN.

## Caso 7

Amenaza: ingeniería social en persona (pretexto). El control que tiene que funcionar es un procedimiento de visitas: ningún técnico externo entra sin aviso previo de TI y sin confirmar su identidad llamando al proveedor a su número oficial. Ahora: no dejarla pasar, pedir que espere afuera, llamar a TI. Capacitar al personal de tienda para que diga "no" sin miedo.

## Caso 8

Amenaza interna (abuso al salir). Faltaron: mínimo privilegio (¿por qué bodega tenía la lista de precios especiales?), control de medios extraíbles, cláusulas de confidencialidad, y revisión de lo que se descarga antes de una salida. Ahora: consultar con asesoría legal sobre el acuerdo de confidencialidad firmado. Para que no se repita: acceso a datos de clientes solo para ventas, bloqueo o registro de USB, acuerdos de confidencialidad, baja de accesos el día de la renuncia.

## Caso 9

Amenaza: ataque a la aplicación web, inyección SQL. Faltó desarrollo seguro: el programa arma la consulta pegando el texto del usuario en lugar de usar consultas con parámetros. Ahora: corregir el formulario, revisar qué datos se vieron, avisar si hay datos personales expuestos según la ley que aplique. Para que no se repita: consultas con parámetros siempre (en Python, `cursor.execute("... WHERE id = ?", (valor,))`), revisión de código, y usar el OWASP Top 10 como lista de verificación.

## Caso 10

Guion modelo:

1. Por qué les toca a ellos: las tiendas atienden teléfono, correo y WhatsApp todo el día.
2. Qué es un phishing, con tres capturas de ejemplos reales de bancos y paqueterías (borrando datos).
3. Las seis señales: urgencia, remitente raro, enlace engañoso, pedido fuera de lo normal, adjunto inesperado, pedido de códigos.
4. La regla de oro: nadie de TI ni del banco les va a pedir su contraseña ni un código.
5. Llamadas falsas: "le hablo del banco" o "le hablo de TI de Tegucigalpa". Qué responder: "lo llamo yo al número oficial".
6. Visitas falsas: técnicos sin aviso no pasan.
7. Fraudes en caja: billetes falsos y cambios de último momento en la forma de pago; procedimiento de la tienda.
8. Qué hacer si ya hicieron clic: no apagar, no esconderlo, avisar de inmediato a TI. Avisar rápido no tiene castigo.
9. Contraseñas: una por sitio, nunca compartir el usuario de la caja.
10. Ejercicio: mostrar cinco mensajes y que voten cuál es falso.
