# 06. Respaldos y recuperación

El respaldo es el control que te salva cuando todos los demás fallaron. Si un ransomware cifra el servidor, si se quema la sala, si un programador borra 200 ventas por error, la pregunta que decide si la empresa sigue operando mañana es: ¿tenemos una copia buena, reciente y que se pueda restaurar? En los casos de los repos de esta organización vimos lo que pasa cuando la respuesta es no. Aquí vamos a ver cómo hacer que la respuesta sea sí.

## Un respaldo no es una copia cualquiera

Un respaldo sirve si cumple cuatro condiciones:

1. Está completo: incluye todo lo que hace falta para volver a operar, no solo algunos archivos.
2. Es reciente: lo suficiente para que lo que se pierde sea aceptable.
3. Está a salvo de lo mismo que daña el original: si el original y la copia están en el mismo disco, en la misma sala o en la misma red, un mismo evento los destruye a los dos.
4. Se puede restaurar, y se sabe cuánto tarda. Un respaldo que nunca se probó es una esperanza, no un control.

## Dos números que decide el negocio

Antes de elegir tecnología, la gerencia tiene que contestar dos preguntas para cada sistema:

| Concepto | Pregunta | Ejemplo para el sistema de ventas |
|---|---|---|
| Punto de recuperación objetivo (RPO) | ¿Cuántos datos podemos perder, medidos en tiempo? | Como mucho las ventas de un día |
| Tiempo de recuperación objetivo (RTO) | ¿Cuánto tiempo podemos estar sin el sistema? | Como mucho 8 horas |

El RPO define cada cuánto se respalda: si solo se aceptan 4 horas de pérdida, un respaldo diario no alcanza. El RTO define dónde y cómo se guarda y cuánto hay que practicar: si hay que volver en 8 horas, no sirve un respaldo que tarda 5 horas en bajar de la nube y otras 5 en restaurarse.

Estos números no los inventa TI: los decide el dueño del proceso, sabiendo cuánto cuesta cada opción. Un RPO de minutos y un RTO de una hora es posible, pero caro.

## Tipos de respaldo

| Tipo | Qué copia | Ventaja | Desventaja |
|---|---|---|---|
| Completo | Todo, cada vez | Restaurar es simple: un solo respaldo | Tarda más y ocupa más |
| Incremental | Solo lo que cambió desde el último respaldo de cualquier tipo | Rápido y chico | Para restaurar hacen falta el completo y todos los incrementales en orden; si uno falla, se pierde lo que sigue |
| Diferencial | Lo que cambió desde el último completo | Para restaurar bastan el completo y el último diferencial | Crece cada día hasta el siguiente completo |

Un esquema común en empresas chicas: completo cada domingo e incrementales cada noche. Para las bases de datos, también, los motores tienen sus propias herramientas de respaldo que aseguran que la copia sea consistente (por ejemplo, el comando `.backup` de SQLite o la API de respaldo que usa el revisor del curso de SQL). Copiar el archivo de una base mientras está en uso puede dar una copia dañada.

## La regla 3 2 1 y sus variantes

Una regla muy difundida para no perderlo todo:

1. 3 copias de los datos (el original y dos respaldos).
2. En 2 tipos de medio o lugares distintos (por ejemplo, un disco local y un servicio en la nube).
3. 1 copia fuera del sitio.

Por el ransomware, se le suele agregar:

4. Una copia desconectada o inmutable: que no se pueda modificar ni borrar desde la red durante un tiempo, ni siquiera con credenciales de administrador. Los atacantes buscan y borran los respaldos antes de cifrar.
5. Cero errores: los respaldos se verifican y las restauraciones se prueban.

## Qué respaldar

No solo las bases de datos. Para volver a operar hace falta:

1. Datos: bases de ventas, inventario y planilla, documentos compartidos, correo si es local.
2. Configuraciones: de routers, switches, firewall, del propio servidor. Sin ellas, reinstalar lleva días.
3. Software y licencias: instaladores de las versiones que se usan, llaves de licencia.
4. Documentación de cómo restaurar: si la única persona que sabe está de vacaciones, el respaldo no sirve.
5. Llaves de cifrado y contraseñas necesarias, guardadas de forma segura y separada.

Y una regla que viene de los casos del repo de auditoría: cada vez que se crea o se mueve una base o un sistema, hay que agregarlo al respaldo. Lo más seguro es tener una lista de lo que se respalda y revisarla contra el inventario cada mes.

## Probar la restauración

Es el paso que casi todos se saltan y el que más importa.

1. Frecuencia: al menos dos veces al año por sistema crítico; mejor cada trimestre.
2. Dónde: en un equipo o ambiente de prueba, nunca encima de producción.
3. Qué se mide: si se restauró completo, cuánto tardó, si el sistema funciona con los datos restaurados (no solo si el archivo aparece).
4. Qué se documenta: fecha, qué se restauró, desde qué copia, tiempo, problemas y quién lo hizo.
5. Qué se hace con los problemas: se corrigen y se vuelve a probar.

### Caso resuelto 1: diseño de respaldos para Comercial El Guayabo

Requisitos acordados con la Gerencia General:

| Sistema | RPO | RTO |
|---|---|---|
| Ventas e inventario | 1 día (mejor 4 horas en diciembre) | 8 horas |
| Planilla | 1 día | 2 días (salvo la semana de pago: 8 horas) |
| Documentos compartidos | 1 día | 2 días |
| Configuraciones de red | 1 semana o cada cambio | 1 día |

Diseño:

1. Respaldo completo los domingos e incremental cada noche de las bases y documentos, a un disco en el servidor (copia rápida para restaurar errores chicos).
2. Copia diaria de esos respaldos a un servicio en la nube con versiones e inmutabilidad de 30 días (fuera del sitio y protegida del ransomware).
3. En diciembre, respaldo adicional de ventas e inventario a las 13:00 (para cumplir el RPO de 4 horas en temporada).
4. Respaldo de la configuración de cada equipo de red después de cada cambio, guardado también en la nube.
5. Revisión diaria (cinco minutos) del resultado de los respaldos por el técnico; el Jefe de Tecnología revisa el resumen semanal.
6. Prueba de restauración trimestral de ventas desde la nube, en un equipo de prueba, midiendo el tiempo; una vez al año, prueba de restaurar el servidor completo.
7. Documento de restauración paso a paso, guardado también fuera del servidor.

Con esto se tratan los riesgos R1 y R7 del registro del tema 03.

### Caso resuelto 2: la cuenta de cuánto tarda

La base de ventas pesa 20 GB y el enlace de internet de Tegucigalpa baja a unos 100 megabits por segundo. ¿Se cumple el RTO de 8 horas restaurando desde la nube?

1. 20 GB son unos 20 por 8, 160 gigabits.
2. A 100 megabits por segundo (0,1 gigabits por segundo), 160 entre 0,1, 1600 segundos, unos 27 minutos, si el enlace va a su máxima velocidad todo el tiempo. En la práctica, contá el doble: casi una hora.
3. Más la restauración en el servidor y la verificación: unas 2 horas en total.

Se cumple. Pero si la base pesara 500 GB, la descarga sola tardaría más de 11 horas a velocidad teórica, y habría que tener una copia local o un plan de restaurar en la nube. Por eso se mide en la prueba y no se supone.

## Respaldos de equipos de usuario y de la nube

1. Las laptops: si la información de trabajo está en carpetas sincronizadas con un servicio de la empresa, perder la laptop no pierde los datos. Hay que configurar qué carpetas se sincronizan y verificar que funciona.
2. Los servicios en la nube (correo, documentos en línea): el proveedor protege su infraestructura, pero muchos no protegen contra que vos borrés algo o que un atacante con tu cuenta lo borre. Revisá qué ofrece el contrato y si hace falta un respaldo aparte.

## Errores comunes

1. Respaldar en un disco conectado al mismo servidor y llamarlo respaldo.
2. No probar nunca una restauración.
3. Respaldar solo datos y olvidar configuraciones y documentación.
4. No revisar si los respaldos terminaron bien.
5. Olvidar agregar al respaldo los sistemas o bases nuevas.
6. Copiar el archivo de una base de datos en uso.
7. Suponer que la nube respalda todo por sí sola.
8. Decidir el RPO y el RTO desde TI sin preguntarle al negocio.

## Preguntas de repaso

1. ¿Qué cuatro condiciones hacen que un respaldo sirva?
2. Explicá RPO y RTO con un ejemplo. ¿Quién los decide?
3. Compará respaldos completos, incrementales y diferenciales.
4. Explicá la regla 3 2 1 y qué se le agrega por el ransomware.
5. ¿Qué hay que respaldar además de los datos?
6. ¿Qué se mide y documenta en una prueba de restauración?
7. Calculá cuánto tarda en bajar un respaldo de 50 GB con un enlace de 50 megabits por segundo.
8. ¿Por qué no alcanza con que el correo esté en la nube?

## Fuentes

1. [INCIBE, copias de seguridad](https://www.incibe.es/empresas/que-te-interesa/copias-seguridad) (es)
2. [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1) (en), control 11, recuperación de datos
3. [NIST SP 800 34 rev. 1, planes de contingencia](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final) (en)
4. [CISA, Stop Ransomware](https://www.cisa.gov/stopransomware) (en), recomendaciones sobre respaldos fuera de línea
