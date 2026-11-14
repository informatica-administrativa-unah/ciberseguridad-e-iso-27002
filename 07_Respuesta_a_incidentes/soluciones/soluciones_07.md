# Tema 07. Soluciones

## Caso 1

Clasificación: medio al inicio (un equipo, posible malware), alto si se confirma que se extiende o roba credenciales. Primera hora: decirle que no apague la PC y que la desconecte del cable o del wifi; abrir la bitácora; confirmar con el antivirus o un técnico remoto qué es; revisar si otros recibieron el mismo correo y borrarlo de todos los buzones; cambiar las contraseñas de la vendedora desde otro equipo; revisar las demás PC de la tienda. Preventivo: filtro de correo, capacitación, usuarios sin permisos de administrador, antivirus centralizado.

## Caso 2

Clasificación: alto (datos sensibles de clientes sin cifrar). Primera hora: cambiar las contraseñas de todas las cuentas que tenía abiertas o guardadas en la laptop (correo, sistemas, banca); cerrar sus sesiones remotas; si hay borrado remoto, activarlo; denunciar la pérdida en el aeropuerto y, si fue robo, ante la autoridad; documentar qué información tenía. Después: evaluar con asesoría legal si hay que avisar a los clientes. Preventivo: cifrado de disco y borrado remoto (riesgo R5 del tema 03).

## Caso 3

Clasificación: alto (dinero). Primera hora: pedir al banco que bloquee la banca en línea y que intente revertir o retener las transferencias (cuanto antes, más posibilidad); cambiar las credenciales de la banca desde un equipo limpio; aislar la PC de la contadora; preservar registros; avisar a la Gerencia, a la asesoría legal y presentar la denuncia. Preventivo: doble factor en la banca, aprobación doble de transferencias, límites, alertas de cada transferencia, no guardar contraseñas en el navegador.

## Caso 4

Clasificación: alto (posible filtración de datos de clientes más fraude). Primera hora: confirmar el correo con el cliente (pedir copia con encabezados); publicar un aviso a clientes para que no paguen a enlaces; buscar de dónde salieron los datos (¿el sistema de ventas?, ¿un correo comprometido?, ¿un proveedor?); revisar accesos recientes a la base de clientes. Asesoría legal sobre obligación de aviso. Preventivo: mínimo privilegio sobre datos de clientes, doble factor, registros de acceso, registros de autenticación de correo del dominio (SPF, DKIM y DMARC).

## Caso 5

Clasificación: medio (no hay robo de datos evidente, pero alguien tiene control del servidor desde hace semanas). Primera hora: no confiar en que el antivirus "lo limpió"; desconectar el servidor de internet si se puede sin detener la venta, o planificar una ventana; copiar registros; averiguar cómo entró (una falla sin actualizar es lo típico). Lo más seguro es reinstalar y restaurar datos desde un respaldo limpio. Preventivo: gestión de vulnerabilidades, monitoreo de rendimiento con alertas, mínimo de servicios expuestos.

## Caso 6

Clasificación: medio, puede pasar a alto si algún intento tiene éxito. Primera hora: revisar si hubo algún ingreso exitoso; bloquear temporalmente las direcciones de origen o limitar los intentos; avisar a los empleados afectados y forzar cambio de contraseña a los que tengan contraseñas débiles o filtradas; confirmar que la VPN exige doble factor. Preventivo: doble factor en la VPN, bloqueo por intentos, contraseñas revisadas contra listas de filtradas. Que sea viernes en la tarde es parte del problema: la preparación tiene que definir quién atiende fuera de horario.

## Ejercicio 7

> Guía: pérdida o robo de un equipo
>
> 1. Cómo se reconoce: el usuario reporta que no encuentra o le robaron una laptop, un celular de la empresa o un disco.
> 2. Primeros 15 minutos: el usuario avisa a TI por teléfono; TI pregunta qué equipo, cuándo y dónde, y qué información y cuentas tenía.
> 3. A quién avisar: Jefe de Tecnología; Gerencia General si tenía datos sensibles; seguridad del lugar y autoridad si fue robo.
> 4. Contención: cambiar contraseñas de las cuentas usadas en el equipo, cerrar sesiones, bloquear el equipo y activar el borrado remoto si existe, revocar certificados o accesos de VPN.
> 5. Evidencia: número de serie, dueño, hora del último uso según los registros, copia de la denuncia.
> 6. Recuperación: equipo de reemplazo configurado, datos desde la sincronización o respaldo.
> 7. Cierre: el Jefe de Tecnología, cuando las credenciales están cambiadas y se evaluó si hubo datos expuestos (si el disco estaba cifrado, normalmente no).

## Ejercicio 8

| Rol u organización | Dato |
|---|---|
| Gerente General, Jefe de Tecnología, técnico de soporte | Celular personal y de trabajo |
| Encargado de RR. HH., Contadora General | Celular |
| Supervisores de cada sucursal | Celular |
| Proveedor de internet y enlaces | Número de soporte, número de contrato |
| Proveedor del sistema de planilla y del servicio en la nube | Soporte y cuenta |
| Banco | Línea de fraude y ejecutivo de cuenta |
| Aseguradora | Número de póliza y contacto |
| Asesoría legal | Celular |
| Autoridad para denuncias y la instancia nacional que atienda incidentes, si existe | Teléfono y dirección |

Dónde: impresa en sobre en la oficina de gerencia y en cada sucursal, en el celular de los tres responsables, y en el gestor de contraseñas de la empresa. Nunca solo en el correo o en el servidor. Se revisa cada seis meses.

## Ejercicio 9

Escenario inicial (minuto 0): lunes 8 de la mañana, La Ceiba reporta que no puede facturar; en el servidor de Tegucigalpa hay archivos con extensión rara. Preguntas: ¿quién decide qué?, ¿qué hacemos en los primeros 15 minutos?, ¿cómo siguen vendiendo las tiendas?

Giro 1 (minuto 10): la copia en la nube no tiene el respaldo del domingo, el último bueno es del jueves. Preguntas: ¿qué se pierde?, ¿cómo se reconstruyen las ventas del viernes al domingo?, ¿se considera pagar?

Giro 2 (minuto 20): un periodista llama porque los atacantes publicaron en un sitio una muestra con datos de clientes. Preguntas: ¿quién habla?, ¿qué se dice?, ¿hay obligación legal de avisar?, ¿a quién?

Giro 3 (minuto 30): se descubre que el atacante entró hace tres semanas con la cuenta de un exempleado. Preguntas: ¿qué más pudo hacer en tres semanas?, ¿qué control falló?, ¿qué cambiamos?

Cierre (minuto 40): cada persona dice una cosa que no sabía que no sabía, y se anotan tres acciones con responsable.

## Ejercicio 10

> Lecciones aprendidas: transferencias no autorizadas
>
> Qué pasó: el 3 de marzo a las 23:05, alguien hizo tres transferencias por 210 000 lempiras con el usuario de la contadora. El análisis mostró que un programa robador de información, instalado al abrir un adjunto el 28 de febrero, sacó la contraseña de la banca guardada en el navegador. La banca no tenía doble factor para transferencias.
>
> Qué funcionó: el banco detectó y avisó a la mañana siguiente; se logró retener una de las tres transferencias; la contadora reportó de inmediato el adjunto sospechoso cuando se le preguntó.
>
> Qué no funcionó: el adjunto pasó el filtro de correo; el antivirus no lo detectó; las contraseñas se guardaban en el navegador; no había doble factor ni doble aprobación para transferencias; no había alertas de transferencias fuera de horario.
>
> Cambios:
> 1. Doble factor y doble aprobación para toda transferencia en la banca. Responsable: Contadora General con el banco. Fecha: 10 de marzo.
> 2. Límite diario de transferencias y alerta por SMS de cada una. Responsable: Contadora General. Fecha: 10 de marzo.
> 3. Prohibir guardar contraseñas en el navegador y dar un gestor de contraseñas al personal administrativo. Responsable: Jefe de Tecnología. Fecha: 31 de marzo.
> 4. Capacitación sobre adjuntos con este caso, sin señalar a nadie. Responsable: Jefe de Tecnología. Fecha: 15 de abril.
> 5. Revisar la configuración del filtro de correo para bloquear tipos de adjuntos ejecutables y comprimidos con contraseña. Responsable: técnico. Fecha: 20 de marzo.
