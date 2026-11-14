# 04. Controles: ISO/IEC 27002, CIS Controls y NIST CSF

En el tema 03 vimos que los riesgos se tratan con controles. Este tema responde: ¿qué controles existen y cómo se ordenan? Hay varios catálogos reconocidos. En las clases de la carrera se estudia la norma ISO/IEC 27002, y en el trabajo vas a encontrar también los CIS Controls y el NIST Cybersecurity Framework. Los tres dicen cosas parecidas con distinta organización, y saber pasar de uno a otro es una habilidad muy valorada.

Una aclaración de derechos de autor: las normas ISO son documentos con derechos de autor que se compran a ISO o a los organismos nacionales de normalización. En este repo no reproducimos su texto ni la lista de sus controles. Explicamos con nuestras palabras cómo está organizada la ISO/IEC 27002 y qué busca cada grupo, y lo relacionamos con los marcos públicos (CIS Controls y NIST CSF), que sí podés leer completos y gratis. Si necesitás el texto de la norma para tu trabajo o tu clase, consultá si tu biblioteca o tu empresa tiene acceso.

## La familia ISO/IEC 27000 en una página

| Norma | Qué es |
|---|---|
| ISO/IEC 27000 | Vocabulario y visión general de la familia |
| ISO/IEC 27001 | Requisitos de un sistema de gestión de seguridad de la información (SGSI). Es la que se certifica. Pide, entre otras cosas, evaluar riesgos y elegir controles; trae en un anexo la lista de controles de referencia |
| ISO/IEC 27002 | Guía para esos controles: para qué sirve cada uno y cómo se puede implementar. No se certifica; es la "explicación" de los controles |
| ISO/IEC 27005 | Guía para la gestión de riesgos de seguridad de la información |

La relación más importante: la 27001 dice qué tiene que tener el sistema de gestión (contexto, liderazgo, riesgos, mejora continua) y que los controles salen de la evaluación de riesgos; la 27002 ayuda a entender e implementar cada control.

## Cómo está organizada la ISO/IEC 27002 (edición 2022)

La edición de 2022 reorganizó los controles. En lugar de los 14 dominios de la versión de 2013, agrupa sus 93 controles en cuatro temas:

| Grupo | Cantidad de controles | Idea central |
|---|---:|---|
| Organizacionales | 37 | Lo que decide y gestiona la organización: reglas, responsabilidades, procesos |
| De personas | 8 | Lo que tiene que ver con quienes trabajan para la organización, antes, durante y después |
| Físicos | 14 | La protección de lugares, equipos y medios en el mundo físico |
| Tecnológicos | 34 | Lo que se configura y se opera en los sistemas y redes |

También cada control tiene atributos que permiten filtrarlo y relacionarlo con otros marcos. Los atributos que define la norma son cinco:

1. Tipo de control: preventivo, detectivo o correctivo.
2. Propiedades de la información que protege: confidencialidad, integridad, disponibilidad.
3. Conceptos de ciberseguridad: identificar, proteger, detectar, responder y recuperar (los mismos nombres de las funciones del NIST CSF).
4. Capacidades operativas: por ejemplo gestión de activos, gestión de identidades y accesos, continuidad.
5. Dominios de seguridad: gobierno, protección, defensa y resiliencia.

Esa idea de atributos es útil aunque no tengás la norma: te obliga a preguntarte, de cualquier control, qué tipo es, qué protege y en qué etapa actúa.

## Grupo 1. Controles organizacionales

### Qué buscan

Que la seguridad no dependa de la buena voluntad de cada persona, sino de decisiones de la organización: que existan reglas, que alguien sea responsable, que se sepa qué se protege y que los procesos sensibles (accesos, proveedores, incidentes, continuidad, cumplimiento) estén definidos. Es el grupo más grande porque la mayoría de los fallos de seguridad son fallos de gestión.

### Temas que cubre, explicados con nuestras palabras

1. Políticas de seguridad aprobadas por la dirección y revisadas.
2. Roles y responsabilidades, y separación de funciones.
3. Saber qué activos e información existen, quién es su dueño y cómo se clasifican.
4. Reglas para dar y quitar accesos.
5. Seguridad en la relación con proveedores y servicios en la nube.
6. Gestión de incidentes, de punta a punta.
7. Continuidad del negocio y de TI ante interrupciones.
8. Cumplimiento de leyes, contratos y protección de datos personales.
9. Inteligencia sobre amenazas: estar al tanto de lo que está atacando a empresas parecidas.

### Casos concretos en Comercial El Guayabo

| Situación | Qué control organizacional falta | Cómo se ve bien implementado |
|---|---|---|
| Nadie sabe cuántas laptops tiene la empresa ni quién las tiene | Inventario de activos con dueño | Hoja o sistema con cada equipo, su responsable y su estado, revisada cada trimestre |
| TI se entera de las renuncias por chisme | Gestión de accesos ligada a RR. HH. | Aviso formal de RR. HH. y baja el mismo día |
| El proveedor del sistema de planilla tiene acceso remoto permanente y nadie sabe quién de su empresa entra | Seguridad con proveedores | Contrato con cláusulas de seguridad, acceso solo cuando se pide y con registro |
| Cuando se cayó el servidor nadie sabía qué hacer primero | Gestión de incidentes y continuidad | Procedimiento escrito, responsables, lista de contactos y prueba anual |

### Relación con los marcos públicos

En el NIST CSF 2.0, la mayoría de estos temas caen en las funciones Gobernar (políticas, roles, riesgo, proveedores) e Identificar (activos, riesgos). En los CIS Controls, se relacionan sobre todo con el 1 (inventario de activos), el 3 (protección de datos, que incluye clasificación), el 15 (proveedores) y el 17 (respuesta a incidentes).

## Grupo 2. Controles de personas

### Qué buscan

Que las personas que trabajan para la organización sean confiables para el puesto, sepan qué se espera de ellas, estén preparadas para reconocer amenazas y que la seguridad no se rompa cuando entran, cambian de puesto o se van. Es el grupo más chico, pero muchos incidentes empiezan por una persona engañada o descontenta.

### Temas que cubre

1. Verificación de antecedentes antes de contratar, proporcional al puesto.
2. Responsabilidades de seguridad en el contrato y acuerdos de confidencialidad.
3. Concientización y capacitación periódicas.
4. Proceso disciplinario conocido.
5. Qué pasa con los accesos y la información al terminar la relación laboral.
6. Reglas para el trabajo remoto.
7. Un canal para que cualquiera reporte algo sospechoso.

### Casos concretos

| Situación | Qué control de personas falta | Cómo se ve bien implementado |
|---|---|---|
| La contadora pagó a una cuenta falsa porque nunca escuchó del fraude de cambio de cuenta | Concientización | Charla anual y recordatorios con casos reales; prueba de phishing trimestral |
| Un vendedor vio un correo raro pero no sabía a quién avisar | Canal de reporte | Un correo o número de TI conocido por todos, y la regla "avisar nunca tiene castigo" |
| El exempleado de bodega se llevó la lista de clientes | Confidencialidad y salida del personal | Acuerdo de confidencialidad firmado al ingresar; devolución de equipos y baja de accesos el día de salida |
| Los gerentes trabajan desde la casa en el wifi del vecino | Trabajo remoto | Regla de usar solo redes de confianza o VPN, y laptops cifradas |

### Relación con los marcos públicos

En CIS Controls, el 14 (concientización y capacitación). En el NIST CSF 2.0, la categoría de concientización y capacitación dentro de Proteger, y los roles y responsabilidades dentro de Gobernar.

## Grupo 3. Controles físicos

### Qué buscan

Que nadie pueda tocar, llevarse, dañar o mirar lo que no debe en el mundo físico, y que los equipos estén protegidos de su entorno: fuego, agua, calor, cortes de energía. Un atacante que entra a la sala de servidores no necesita ninguna contraseña.

### Temas que cubre

1. Perímetros y áreas seguras, y control de quién entra.
2. Protección de oficinas y salas, incluida la vigilancia.
3. Protección contra amenazas del entorno (incendio, inundación, temperatura).
4. Escritorio y pantalla limpios.
5. Ubicación y protección de equipos, incluidos los que salen de la oficina.
6. Medios de almacenamiento (discos, USB, papel): uso, traslado y destrucción segura.
7. Servicios de apoyo como electricidad y aire acondicionado, y el cableado.
8. Mantenimiento de equipos y su retiro o reutilización seguros.

### Casos concretos

| Situación | Qué control físico falta | Cómo se ve bien implementado |
|---|---|---|
| La sala de servidores también es bodega de papel | Áreas seguras y protección del entorno | Sala solo para TI, con llave y registro de entradas, sin material inflamable |
| Se tiró a la basura un disco viejo del servidor sin borrar | Eliminación segura de medios | Borrado seguro o destrucción física, con registro |
| La planilla impresa quedó en la impresora del pasillo | Escritorio limpio e impresión segura | Impresión retenida con código; nada sensible a la vista |
| Un corte de luz apagó el servidor de golpe y dañó la base | Servicios de apoyo | UPS con apagado ordenado y mantenimiento |

### Relación con los marcos públicos

Los CIS Controls se enfocan en lo técnico y tocan poco lo físico. En el NIST CSF 2.0, la protección física está en Proteger (dentro de la seguridad de las plataformas y la resiliencia de la infraestructura). Para el detalle, el catálogo público NIST SP 800 53 tiene una familia completa de protección física y del entorno (PE).

## Grupo 4. Controles tecnológicos

### Qué buscan

Que los sistemas, las redes y las aplicaciones estén configurados, operados y vigilados de forma que protejan la información: quién entra y cómo se autentica, qué puede hacer, qué queda registrado, cómo se protegen los datos, cómo se detectan los ataques, cómo se recupera todo.

### Temas que cubre

1. Equipos de usuario seguros.
2. Derechos de acceso privilegiado y autenticación segura.
3. Protección contra malware y gestión de vulnerabilidades técnicas.
4. Configuración segura y su control.
5. Respaldos y redundancia.
6. Registros (logs), monitoreo y sincronización de la hora.
7. Seguridad de redes, separación de redes y filtrado web.
8. Uso de criptografía.
9. Desarrollo seguro, pruebas y separación de ambientes.
10. Gestión de cambios técnicos.
11. Prevención de fuga de datos y enmascaramiento de datos.

### Casos concretos

| Situación | Qué control tecnológico falta | Cómo se ve bien implementado |
|---|---|---|
| El correo de la contadora se abrió con una contraseña robada | Autenticación segura | Doble factor en el correo y en los accesos remotos |
| El ransomware cifró también el respaldo conectado | Respaldos | Copia diaria fuera del sitio, aislada, con versiones y pruebas de restauración |
| El wifi de clientes llegaba a las cajas | Separación de redes | VLAN de invitados sin acceso a la red interna (curso de redes, tema 06) |
| El formulario web permitía inyección SQL | Desarrollo seguro | Consultas con parámetros y revisión de código |
| Nadie se dio cuenta de 4 ingresos de un exempleado | Registros y monitoreo | Registro de ingresos revisado, con alerta de ingresos de cuentas sin uso o fuera de horario |
| Los cambios se probaban directo en producción | Separación de ambientes y gestión de cambios | Ambiente de pruebas con copia de la base, aprobación antes del pase |

### Relación con los marcos públicos

Este grupo es donde más se parecen los tres marcos. En CIS Controls corresponde a casi todos: 2 (inventario de software), 4 (configuración segura), 5 y 6 (cuentas y accesos), 7 (vulnerabilidades), 8 (registros), 9 (correo y navegador), 10 (malware), 11 (recuperación de datos), 12 y 13 (red), 16 (software de aplicaciones). En el NIST CSF 2.0 se reparte entre Proteger, Detectar y Recuperar.

## Los CIS Controls v8.1

Los CIS Controls son una lista priorizada de 18 controles, con salvaguardas concretas, pensada para que una organización sepa por dónde empezar. Son gratuitos.

| N.° | Control (traducción nuestra) |
|---:|---|
| 1 | Inventario y control de los activos de la empresa |
| 2 | Inventario y control del software |
| 3 | Protección de datos |
| 4 | Configuración segura de activos y software |
| 5 | Gestión de cuentas |
| 6 | Gestión del control de acceso |
| 7 | Gestión continua de vulnerabilidades |
| 8 | Gestión de registros de auditoría |
| 9 | Protección del correo y del navegador |
| 10 | Defensas contra malware |
| 11 | Recuperación de datos |
| 12 | Gestión de la infraestructura de red |
| 13 | Monitoreo y defensa de la red |
| 14 | Concientización y capacitación en seguridad |
| 15 | Gestión de proveedores de servicios |
| 16 | Seguridad del software de aplicaciones |
| 17 | Gestión de la respuesta a incidentes |
| 18 | Pruebas de penetración |

Su gran aporte son los grupos de implementación. El grupo 1 (IG1) reúne las salvaguardas mínimas que cualquier organización debería tener, pensado para empresas chicas con poco personal de TI, como Comercial El Guayabo. IG2 e IG3 agregan más para organizaciones con más riesgo y recursos.

## El NIST Cybersecurity Framework 2.0

El CSF organiza los resultados de seguridad en seis funciones. No dice cómo hacer cada cosa; dice qué resultado hay que lograr, y se puede usar con cualquier catálogo de controles.

| Función | Pregunta que responde |
|---|---|
| Gobernar | ¿Quién decide, con qué estrategia, qué riesgo se acepta y cómo se manejan los proveedores? |
| Identificar | ¿Qué tenemos, qué riesgos hay y qué hay que mejorar? |
| Proteger | ¿Qué hacemos para que no pase? |
| Detectar | ¿Cómo nos damos cuenta cuando pasa? |
| Responder | ¿Qué hacemos cuando pasa? |
| Recuperar | ¿Cómo volvemos a la normalidad? |

## Tabla de relación entre los tres

Es una relación aproximada para orientarse, hecha por nosotros. Para relaciones oficiales entre marcos, el NIST y el CIS publican sus propios cruces.

| Grupo ISO/IEC 27002 | Funciones del NIST CSF 2.0 más relacionadas | CIS Controls más relacionados |
|---|---|---|
| Organizacionales | Gobernar, Identificar, Responder, Recuperar | 1, 3, 15, 17 |
| De personas | Gobernar, Proteger | 14 |
| Físicos | Proteger | Pocos; ver NIST SP 800 53, familia PE |
| Tecnológicos | Proteger, Detectar, Recuperar | 2, 4 a 13, 16, 18 |

## Cómo se eligen los controles

No se implementan todos los controles de un catálogo porque sí. Se eligen según los riesgos (tema 03):

1. Para cada riesgo importante, se buscan los controles que lo reducen.
2. Se revisa el catálogo completo para no olvidar ninguno relevante.
3. Se documenta, para cada control del catálogo, si se aplica o no y por qué. En el mundo ISO/IEC 27001 ese documento se llama declaración de aplicabilidad.
4. Se implementan por prioridad: los que más riesgo bajan con menos esfuerzo primero.

### Caso resuelto: del registro de riesgos al plan de controles

Con el registro de riesgos del tema 03:

| Riesgo | Control | Grupo ISO/IEC 27002 | CIS | NIST CSF | Prioridad |
|---|---|---|---|---|---:|
| R1 Ransomware | Copia diaria fuera del sitio con versiones y prueba trimestral | Tecnológico | 11 | Recuperar | 1 |
| R1 Ransomware | Doble factor en correo y acceso remoto | Tecnológico | 6 | Proteger | 1 |
| R1 Ransomware | Capacitación y prueba de phishing | De personas | 14 | Proteger | 2 |
| R1 Ransomware | Plan de respuesta a incidentes | Organizacional | 17 | Responder | 2 |
| R2 Falso proveedor | Confirmación telefónica de cambios de cuenta y doble aprobación | Organizacional | (proceso de negocio) | Proteger | 1 |
| R3 Exempleados | Aviso de RR. HH. y baja el mismo día | Organizacional y de personas | 5 | Proteger | 1 |
| R4 Wifi de clientes | Separar la red de invitados | Tecnológico | 12 | Proteger | 2 |
| R5 Laptops | Cifrado de disco y llaves guardadas | Tecnológico | 3 | Proteger | 2 |
| R6 Enlace de La Ceiba | Enlace de respaldo | Tecnológico | 12 | Recuperar | 3 |
| R7 Incendio | Sala limpia, extintor, seguro; copia fuera del sitio | Físico y organizacional | 11 | Proteger, Recuperar | 3 |
| Todos | Inventario de activos con dueño | Organizacional | 1 | Identificar | 1 |

Fijate que el inventario de activos aparece con prioridad 1 aunque no trate un riesgo en particular: sin saber qué hay, no se puede proteger ni actualizar nada. Por eso los CIS Controls lo ponen primero.

## Errores comunes

1. Creer que la ISO/IEC 27002 se certifica. Se certifica la 27001.
2. Implementar controles por lista, sin evaluación de riesgos.
3. Confundir un grupo de la 27002 con un área de la empresa: los controles organizacionales no son "de gerencia" solamente, ni los tecnológicos "de TI" solamente.
4. Descuidar los grupos de personas y físicos por ser "poco técnicos".
5. Copiar el texto de una norma con derechos de autor en trabajos o repositorios públicos.
6. Pensar que un marco es mejor que otro en abstracto. Se elige según lo que pide el cliente, el regulador o el contrato, y se pueden usar juntos.

## Preguntas de repaso

1. ¿Qué diferencia hay entre la ISO/IEC 27001 y la 27002?
2. Nombrá los cuatro grupos de controles de la 27002 y qué busca cada uno, con tus palabras.
3. ¿Qué son los atributos de los controles y para qué sirven?
4. Dá dos casos concretos de cada grupo en una empresa que conozcás.
5. ¿Qué es el IG1 de los CIS Controls y por qué es útil para una empresa chica?
6. Nombrá las seis funciones del NIST CSF 2.0 y la pregunta que responde cada una.
7. ¿Por qué los controles se eligen a partir de los riesgos?
8. ¿Qué es una declaración de aplicabilidad?

## Fuentes

1. [Página de la ISO/IEC 27002:2022 en el catálogo de ISO](https://www.iso.org/standard/75652.html) (en), donde se describe y se vende la norma
2. [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1) (en) y [lista de los 18 controles](https://www.cisecurity.org/controls/cis-controls-list) (en)
3. [NIST Cybersecurity Framework 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) (en, PDF) y [su página](https://www.nist.gov/cyberframework) (en)
4. [NIST SP 800 53 rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) (en), catálogo público de controles con familias como PE (física) y AC (acceso)
5. [INCIBE, políticas de seguridad para la pyme](https://www.incibe.es/empresas/herramientas/politicas) (es)
