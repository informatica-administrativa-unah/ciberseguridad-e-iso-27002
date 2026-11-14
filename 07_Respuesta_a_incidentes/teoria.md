# 07. Respuesta a incidentes

Tarde o temprano algo va a pasar: un correo malicioso que alguien abrió, una cuenta robada, un ransomware, una laptop perdida. La diferencia entre un susto y un desastre casi nunca está en el ataque, sino en la respuesta: qué tan rápido se detectó, si alguien sabía qué hacer, si se tomaron buenas decisiones bajo presión y si se aprendió algo. Este tema explica cómo prepararse y cómo responder, con dos casos completos sobre Comercial El Guayabo.

## Evento e incidente

1. Evento: cualquier cosa observable en un sistema o red. Un inicio de sesión, un correo recibido, una alerta del antivirus.
2. Incidente de seguridad: un evento (o varios) que pone en riesgo o afecta la confidencialidad, integridad o disponibilidad de la información, o que viola una política de seguridad.

No todo evento es un incidente. Un inicio de sesión fallido es un evento; cien seguidos contra la cuenta de la gerente desde otro país probablemente son un incidente. Decidir eso es parte del trabajo de análisis.

## El ciclo de respuesta

La guía pública más usada es la NIST SP 800 61. Su revisión 3 (2025) organiza la respuesta según las funciones del NIST CSF 2.0: la preparación cae en Gobernar, Identificar y Proteger; el manejo del incidente en Detectar, Responder y Recuperar; y la mejora continua atraviesa todo. Para aprender, sigue siendo muy útil el ciclo clásico de fases de la versión anterior, que es el que vas a encontrar en la mayoría de libros y cursos:

1. Preparación.
2. Detección y análisis.
3. Contención, erradicación y recuperación.
4. Actividades posteriores (lecciones aprendidas).

No es una línea recta: durante la contención aparece información nueva que obliga a volver a analizar.

## Fase 1. Preparación

Todo lo que se hace antes de que pase algo. Es la fase que más define el resultado.

1. Equipo y roles: quién coordina, quién decide (por ejemplo, desconectar una sucursal), quién comunica, quién hace el trabajo técnico, quién es el contacto legal. En una empresa chica pueden ser tres personas con dos sombreros cada una, pero tiene que estar escrito.
2. Contactos a mano y fuera del sistema afectado: gerencia, TI, proveedores (internet, sistema de ventas, nube), banco, asesoría legal, aseguradora, autoridades. Si el correo está comprometido, la lista de contactos no puede estar solo en el correo.
3. Inventario de activos y diagrama de red actualizados (no se puede contener lo que no se sabe que existe).
4. Registros activados y guardados donde un atacante no los pueda borrar, con la hora sincronizada.
5. Respaldos probados (tema 06).
6. Guías de respuesta (playbooks) para los incidentes más probables: phishing, cuenta comprometida, ransomware, pérdida de equipo, fraude de pagos.
7. Un canal claro para que cualquier empleado reporte algo raro, y la regla de que reportar nunca se castiga.
8. Práctica: un ejercicio de mesa una vez al año, donde se simula un caso y cada quien dice qué haría.

## Fase 2. Detección y análisis

### De dónde vienen las señales

1. Personas: "me llegó un correo raro", "mis archivos tienen una extensión extraña", "el cliente dice que le cambiamos la cuenta del banco".
2. Herramientas: antivirus, alertas de inicio de sesión, alertas del servicio de correo.
3. Terceros: un proveedor, un cliente o un banco que avisa.
4. Señales de rendimiento: equipos lentos, mucho tráfico de salida, discos que se llenan.

En empresas chicas, la mayoría de los incidentes los detectan personas. Por eso el canal de reporte y la capacitación importan tanto.

### Análisis inicial (triaje)

Preguntas para las primeras horas:

1. ¿Es real? Confirmar con evidencia antes de movilizar a todos.
2. ¿Qué está afectado? Equipos, cuentas, datos, sucursales.
3. ¿Sigue activo? ¿Se está extendiendo?
4. ¿Qué tan grave es?

### Clasificar la gravedad

Una escala simple ayuda a decidir quién se entera y qué tan rápido:

| Nivel | Criterio | Quién se entera | Tiempo de respuesta |
|---|---|---|---|
| Bajo | Un equipo o una cuenta, sin datos sensibles, contenido | TI | Mismo día |
| Medio | Varias cuentas o equipos, o datos internos expuestos | TI y Gerencia General | Unas horas |
| Alto | Sistemas críticos detenidos, datos personales o dinero en riesgo, o se extiende | Todo el equipo de respuesta y Gerencia General de inmediato | Inmediato |

### Documentar desde el primer minuto

Una bitácora del incidente con fecha y hora de cada observación, decisión y acción, y quién la tomó. Sirve para coordinar, para el análisis posterior, para el seguro y, si hace falta, para un proceso legal. Se lleva en un lugar no afectado (un cuaderno sirve).

### Preservar la evidencia

Antes de "limpiar", pensar en lo que se va a necesitar después para entender qué pasó:

1. No apagar sin pensar: apagar borra lo que está en memoria. Muchas veces es mejor desconectar de la red y dejar encendido hasta que alguien decida.
2. Copiar los registros relevantes antes de que se sobrescriban.
3. Fotografiar pantallas con notas de rescate o mensajes.
4. Si puede haber un proceso legal, mantener una cadena de custodia: quién tuvo cada evidencia, cuándo y qué hizo con ella. Si no hay experiencia en esto, pedir ayuda especializada antes de tocar.

## Fase 3. Contención, erradicación y recuperación

### Contención

El objetivo es detener el daño y evitar que se extienda. Hay decisiones difíciles porque contener suele tener un costo para el negocio:

1. Contención de corto plazo: desconectar un equipo de la red, bloquear una cuenta, cerrar sesiones, bloquear un dominio o una dirección.
2. Contención de largo plazo: separar una red, poner reglas temporales en el firewall, cambiar todas las contraseñas de un grupo, mientras se prepara la erradicación.

Quién decide desconectar una sucursal entera tiene que estar definido en la preparación, no discutirse en medio del incidente.

### Erradicación

Eliminar la causa: el malware, las cuentas creadas por el atacante, las puertas traseras, la vulnerabilidad que usó para entrar. Si no se encuentra cómo entró, va a volver a entrar por el mismo lugar. Muchas veces lo más seguro es reinstalar los equipos desde cero en vez de "limpiarlos".

### Recuperación

Volver a operar de forma segura:

1. Restaurar desde respaldos que se sabe que están limpios (de antes de la intrusión).
2. Cambiar credenciales.
3. Volver a conectar por partes y vigilar de cerca por un tiempo.
4. Confirmar con los usuarios que todo funciona.

## Fase 4. Lecciones aprendidas

Una o dos semanas después, una reunión sin buscar culpables:

1. ¿Qué pasó y en qué orden? (La bitácora ayuda.)
2. ¿Qué funcionó bien?
3. ¿Qué no funcionó o tardó demasiado?
4. ¿Qué vamos a cambiar, quién y para cuándo?

El resultado se agrega al registro de riesgos (tema 03) y a los controles (tema 04). Un incidente que no deja cambios se va a repetir.

## Comunicación

1. Interna: qué saben los empleados y qué tienen que hacer (por ejemplo, "no enciendan las PC hasta nuevo aviso"). Un mensaje claro evita que cada quien intente arreglar por su cuenta.
2. Clientes y proveedores: si sus datos o su dinero están en riesgo, tienen que saberlo pronto y con información útil ("no paguen a ninguna cuenta distinta de la de siempre").
3. Autoridades y obligaciones legales: según el país y el tipo de datos, puede haber obligación de reportar una filtración de datos personales en un plazo. Averiguá qué aplica a tu organización antes de que pase algo, con asesoría legal. Para delitos (fraude, extorsión), se presenta la denuncia ante la autoridad que corresponda.
4. Medios y redes: una sola voz autorizada.

## Caso resuelto 1: ransomware el lunes en la mañana

Lunes, 7:40. La cajera de Tegucigalpa llama a TI: el sistema no abre y en la pantalla del servidor hay una nota que pide un rescate. Los archivos de la carpeta compartida terminan en `.locked`.

| Hora | Acción | Fase | Por qué |
|---|---|---|---|
| 7:45 | El técnico confirma la nota y los archivos cifrados. Avisa al Jefe de Tecnología. Abre la bitácora | Detección | Confirmar antes de movilizar |
| 7:55 | Se clasifica como alto: sistema crítico detenido. Se avisa a la Gerencia General | Análisis | La escala lo define |
| 8:00 | Se desconecta el servidor de la red (sin apagarlo) y se desconectan los enlaces WAN hacia San Pedro Sula y La Ceiba | Contención | Evitar que se extienda; preservar la memoria |
| 8:10 | Mensaje a todo el personal: no encender ni usar las PC de Tegucigalpa hasta nuevo aviso; las sucursales venden con facturas manuales | Comunicación | Evitar daño y seguir vendiendo |
| 8:20 | Se fotografían la nota y los nombres de archivo; se copian los registros del servidor y del router a un disco limpio | Evidencia | Antes de tocar nada más |
| 8:30 | Se revisa la copia en la nube: el respaldo del domingo 23:00 está intacto (inmutable) | Recuperación | Saber si se puede restaurar sin pagar |
| 9:00 | La Gerencia decide no pagar. Se avisa a la aseguradora y a la asesoría legal | Decisión | Hay respaldo, y pagar no garantiza nada |
| 9:30 | El análisis de registros muestra un ingreso por escritorio remoto el sábado con la cuenta del técnico, desde el extranjero | Análisis | Entender cómo entró |
| 10:00 | Se bloquean todas las cuentas de administrador y se cambian sus contraseñas desde un equipo limpio; se cierra el escritorio remoto expuesto a internet | Erradicación | Cerrar la puerta por donde entró |
| 10:30 a 15:00 | Se reinstala el servidor desde cero y se restaura desde la nube; se revisan las PC una por una | Erradicación y recuperación | No confiar en equipos que el atacante tocó |
| 15:30 | Sistema de ventas funcionando con los datos del domingo; se registran las ventas manuales de la mañana | Recuperación | RPO y RTO cumplidos: datos del domingo, unas 8 horas |
| 16:00 | Se reconectan las sucursales y se vigilan los registros durante la semana | Recuperación | Por si queda algo |
| Semana siguiente | Lecciones aprendidas | Posterior | Ver abajo |

Lecciones aprendidas:

1. Funcionó: la copia inmutable en la nube (sin ella, la empresa hubiera estado ante la decisión de pagar), la decisión rápida de desconectar, las facturas manuales.
2. No funcionó: el escritorio remoto estaba expuesto a internet sin doble factor, y la contraseña del técnico era débil.
3. Cambios: quitar el escritorio remoto de internet y usar VPN con doble factor; alertas de inicio de sesión desde el extranjero; revisión de las contraseñas de las cuentas privilegiadas. Responsable: Jefe de Tecnología, en dos semanas.
4. Pendiente de análisis: si los atacantes copiaron datos antes de cifrar. Si se confirma que salieron datos personales de clientes, la asesoría legal define a quién hay que avisar.

## Caso resuelto 2: correo de la contadora comprometido

Un proveedor llama: recibió un correo de la contadora pidiendo que confirme sus datos bancarios en un enlace. La contadora no mandó nada.

1. Detección: aviso de un tercero. Se confirma en el registro de inicios de sesión del correo: ingresos desde otro país el día anterior, y una regla nueva que reenvía todo el correo a una dirección externa.
2. Clasificación: alto. Hay riesgo de fraude de pagos y la cuenta tiene información de proveedores.
3. Contención: cambiar la contraseña de la contadora desde un equipo limpio, cerrar todas sus sesiones, borrar la regla de reenvío, activar doble factor.
4. Análisis: ¿qué correos se mandaron desde la cuenta? ¿A quién? ¿Se descargaron adjuntos con datos? ¿Cómo se robó la contraseña? (Un phishing de la semana pasada que imitaba la página del correo.)
5. Comunicación: avisar a todos los proveedores y clientes que recibieron correos falsos: que no hagan clic y que ignoren cualquier pedido de cambio de datos bancarios; avisar al banco.
6. Erradicación: revisar la laptop de la contadora por si hay malware; buscar si otras personas recibieron el mismo phishing y escribieron su contraseña.
7. Lecciones aprendidas: doble factor obligatorio en todo el correo; alerta de reglas de reenvío externas; capacitación con este caso real (sin señalar a la persona).

## Guía de respuesta: plantilla corta

Para cada tipo de incidente probable, una página así:

1. Cómo se reconoce.
2. Primeros 15 minutos: qué hacer y qué no.
3. A quién avisar y cómo.
4. Cómo contener.
5. Qué evidencia guardar.
6. Cómo se recupera.
7. Quién cierra el incidente.

## Errores comunes

1. No tener nada preparado y improvisar.
2. Apagar todo de inmediato y perder evidencia, o lo contrario: dejar conectado un equipo que está infectando a los demás.
3. Restaurar sin saber cómo entró el atacante, y que vuelva a entrar.
4. Restaurar desde un respaldo que ya estaba infectado.
5. Tener la lista de contactos solo en el sistema caído.
6. Esconder el incidente o castigar a quien lo reportó: la próxima vez nadie avisa.
7. No hacer la reunión de lecciones aprendidas.
8. Descubrir en medio del incidente que había obligación legal de avisar en un plazo.

## Preguntas de repaso

1. ¿Qué diferencia hay entre un evento y un incidente? Dá un ejemplo de cada uno.
2. Nombrá las cuatro fases del ciclo clásico y qué se hace en cada una.
3. ¿Qué tiene que estar listo antes de un incidente? Nombrá seis cosas.
4. ¿Por qué a veces no conviene apagar un equipo comprometido?
5. ¿Qué es la cadena de custodia y cuándo importa?
6. En el caso 1, ¿qué decisión hubiera cambiado todo si la copia en la nube no hubiera sido inmutable?
7. ¿Qué se pregunta en la reunión de lecciones aprendidas y qué tiene que salir de ella?
8. ¿A quién hay que comunicar un incidente y por qué cada uno?

## Fuentes

1. [NIST SP 800 61 rev. 3, recomendaciones para la respuesta a incidentes](https://csrc.nist.gov/pubs/sp/800/61/r3/final) (en)
2. [INCIBE, respuesta a incidentes para empresas](https://www.incibe.es/empresas/que-te-interesa/respuesta-incidentes) (es)
3. [CISA, Stop Ransomware](https://www.cisa.gov/stopransomware) (en), con una guía de respuesta al ransomware
4. [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1) (en), control 17
5. [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework) (en)
