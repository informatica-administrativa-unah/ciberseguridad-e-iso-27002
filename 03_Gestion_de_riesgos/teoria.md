# 03. Gestión de riesgos de seguridad

Ninguna empresa puede protegerse de todo: no hay dinero, tiempo ni personas para eso. La gestión de riesgos es la forma ordenada de decidir qué proteger primero, cuánto invertir y qué riesgos aceptar con los ojos abiertos. Es el centro de cualquier programa de seguridad serio, y es lo que piden tanto la familia de normas ISO/IEC 27000 como el NIST Cybersecurity Framework. Si entendés este tema, entendés por qué se eligen los controles del tema 04.

## El proceso completo

La gestión de riesgos es un ciclo que no termina. Lo que sigue es el proceso general que comparten las guías públicas (la NIST SP 800 30 para la evaluación, y la idea de gobernar el riesgo de la función "Gobernar" del NIST CSF 2.0):

1. Establecer el contexto: qué se va a analizar, quién decide y qué criterios se usan para medir.
2. Identificar los activos y valorarlos.
3. Identificar amenazas y vulnerabilidades.
4. Identificar los controles que ya existen.
5. Estimar probabilidad e impacto, y calcular el nivel de riesgo.
6. Evaluar: comparar con lo que la organización está dispuesta a aceptar y priorizar.
7. Tratar: decidir qué hacer con cada riesgo.
8. Aceptar formalmente el riesgo residual.
9. Comunicar y monitorear, y volver a empezar.

Vamos paso por paso con Comercial El Guayabo.

## Paso 1. Contexto

Se decide:

1. Alcance: en este caso, la información y los sistemas que soportan las ventas, el inventario y la planilla.
2. Quién es responsable: la Gerencia General decide; el Jefe de Tecnología coordina el análisis; cada jefe de área es dueño de los riesgos de su proceso.
3. Criterios de impacto y probabilidad, en términos que la empresa entienda. Sin esto, cada persona califica distinto.

Escalas acordadas para el caso:

| Nivel | Impacto | Probabilidad |
|---:|---|---|
| 1 | Menos de 10 000 lempiras, sin interrupción, sin datos personales | Menos de una vez cada 10 años |
| 2 | Hasta 50 000 lempiras o unas horas de interrupción | Una vez cada 5 a 10 años |
| 3 | Hasta 200 000 lempiras, un día sin facturar o datos internos expuestos | Una vez cada 2 a 5 años |
| 4 | Hasta un millón, dos o tres días sin facturar, o datos personales de clientes expuestos | Una vez al año o cada dos años |
| 5 | Más de un millón, más de tres días, problema legal grave o daño serio a la reputación | Varias veces al año |

Apetito de riesgo: la Gerencia acepta riesgos bajos (1 a 7) sin acción, quiere un plan para los medios (8 a 14) y exige tratamiento inmediato de los altos (15 a 25).

## Paso 2. Activos y su valor

Un activo es todo lo que tiene valor y necesita protección: información, sistemas, equipos, personas, servicios, reputación. Se arma un inventario y se valora cada activo según cuánto le duele a la empresa perder su confidencialidad, su integridad o su disponibilidad.

| Activo | Dueño | C | I | D | Comentario |
|---|---|---:|---:|---:|---|
| Base de ventas e inventario | Jefe de Ventas | 3 | 5 | 5 | Sin ella no se factura; errores afectan cobros e impuestos |
| Base de planilla | Encargado de RR. HH. | 5 | 5 | 3 | Salarios y datos personales; un día de atraso se aguanta |
| Datos de clientes | Jefe de Ventas | 4 | 3 | 3 | Datos personales y de empresas |
| Servidor de Tegucigalpa | Jefe de Tecnología | 3 | 4 | 5 | Aloja todo lo anterior |
| Enlaces WAN e internet | Jefe de Tecnología | 2 | 3 | 4 | Sin ellos las sucursales no facturan en línea |
| Correo electrónico | Jefe de Tecnología | 4 | 4 | 3 | Canal de pagos y proveedores |
| Laptops de gerencia | Cada usuario | 4 | 3 | 2 | Información sensible que sale de la oficina |

La valoración no es exacta; lo que importa es que sea razonada y que la acepten los dueños.

## Paso 3. Amenazas y vulnerabilidades

Para cada activo importante se pregunta qué le puede pasar (amenaza, tema 02) y por qué debilidad (vulnerabilidad). Fuentes para identificarlas: entrevistas, incidentes pasados, resultados de auditorías, escaneos de vulnerabilidades, listas de amenazas comunes.

En el caso de la empresa, el análisis encontró, entre otras:

1. Respaldos en un disco conectado al servidor, sin pruebas.
2. Cuentas de exempleados activas.
3. Sin doble factor en el correo ni en el acceso remoto.
4. Wifi de clientes de La Ceiba en la misma red que las cajas.
5. Sin procedimiento de verificación de cambios de cuenta de proveedores.
6. Laptops de gerencia sin cifrar.

## Paso 4. Controles existentes

Antes de calificar se mira qué ya hay, porque reduce la probabilidad o el impacto: antivirus actualizado, UPS, firewall básico del router, altas de usuarios bien autorizadas. Si no se toma en cuenta, se sobreestima el riesgo y se gasta en lo que ya funciona.

## Paso 5. Estimar el riesgo

Riesgo = probabilidad por impacto, con la matriz 5 por 5 del repo de auditoría. Se califica cada escenario, escrito con la forma "que amenaza aproveche vulnerabilidad y cause impacto sobre activo".

## Paso 6. Evaluar y priorizar: el registro de riesgos

El resultado se guarda en un registro de riesgos, que es el documento central del proceso.

### Caso resuelto 1: registro de riesgos de Comercial El Guayabo

| Ref. | Escenario | Controles existentes | P | I | Nivel | Tratamiento | Controles nuevos | Dueño | P res. | I res. | Residual |
|---|---|---|---:|---:|---:|---|---|---|---:|---:|---:|
| R1 | Que un ransomware entre por phishing, cifre el servidor y el respaldo conectado, y detenga la facturación | Antivirus | 4 | 5 | 20 | Mitigar | Copia en la nube con versiones; doble factor; filtro de correo; capacitación; prueba de restauración trimestral | Jefe de Tecnología | 3 | 3 | 9 |
| R2 | Que un falso proveedor logre que se pague a una cuenta ajena | Ninguno | 3 | 4 | 12 | Mitigar | Confirmación telefónica de cambios de cuenta; doble aprobación de pagos | Contadora General | 1 | 4 | 4 |
| R3 | Que un exempleado use su cuenta activa para alterar el inventario | Altas autorizadas | 4 | 4 | 16 | Mitigar | Aviso de salidas de RR. HH.; cruce mensual | Encargado de RR. HH. | 1 | 4 | 4 |
| R4 | Que alguien conectado al wifi de clientes de La Ceiba llegue a las cajas | Contraseña del wifi | 3 | 4 | 12 | Mitigar | Separar el wifi en su propia VLAN sin acceso interno | Técnico de soporte | 1 | 4 | 4 |
| R5 | Que se pierda o roben una laptop de gerencia y se expongan datos | Ninguno | 3 | 4 | 12 | Mitigar | Cifrado de disco con llave de recuperación guardada | Jefe de Tecnología | 3 | 1 | 3 |
| R6 | Que se caiga el enlace de La Ceiba en temporada alta | Ninguno | 3 | 3 | 9 | Mitigar | Enlace de respaldo por San Pedro Sula; modo fuera de línea en la caja | Jefe de Tecnología | 3 | 2 | 6 |
| R7 | Que un incendio destruya la sala de servidores | Extintor | 1 | 5 | 5 | Transferir y mitigar | Seguro de equipos; copia en la nube (mismo control de R1) | Gerencia General | 1 | 3 | 3 |
| R8 | Que el sistema de bodega viejo, sin soporte del fabricante, tenga una falla explotable | Está solo en la red interna | 2 | 3 | 6 | Aceptar | Reemplazo previsto el próximo año | Gerencia General | 2 | 3 | 6 |

Cómo se leen las columnas: P e I son probabilidad e impacto antes de los controles nuevos; "P res." e "I res." después; "Residual" es el producto. Fijate:

1. En R1 bajan la probabilidad (doble factor, filtro, capacitación) y el impacto (copia en la nube y restauración probada: se recupera en horas).
2. En R5 la probabilidad no cambia (las laptops se siguen perdiendo), pero el impacto baja a 1 porque los datos cifrados no se pueden leer.
3. R8 está dentro del apetito (6, bajo) y se acepta, por escrito, con fecha de revisión.
4. Prioridad de acción: R1, R3, luego R2, R4 y R5, luego R6.

## Paso 7. Tratamiento

Las cuatro opciones del repo de auditoría (mitigar, transferir, evitar, aceptar) aplican igual. Algunas ideas para elegir:

1. Primero lo que baja mucho riesgo con poco costo: doble factor, confirmación telefónica de pagos, cruce de bajas. Son casi gratis.
2. Un control puede servir para varios riesgos: la copia en la nube trata R1 y R7.
3. Transferir no elimina: el seguro paga los equipos, pero no devuelve los datos ni los clientes perdidos.
4. Evitar es válido: si un servicio expuesto a internet no se usa, apagarlo elimina el riesgo.

## Paso 8. Aceptación del riesgo residual

El dueño del riesgo y la dirección firman que conocen el riesgo residual y lo aceptan. Esto es importante por dos razones: obliga a que alguien con autoridad decida, y deja constancia de que no fue un descuido.

## Paso 9. Comunicar y monitorear

1. Revisar el registro al menos una vez al año y cada vez que pasa algo importante: un incidente, un sistema nuevo, una sucursal nueva.
2. Seguir los planes de tratamiento como si fueran hallazgos de auditoría: responsable, fecha, evidencia.
3. Medir: cuántas cuentas de exempleados se encontraron este mes, cuántos respaldos fallaron, cuántas personas cayeron en una prueba de phishing.

## Análisis cualitativo y cuantitativo

Lo de arriba es cualitativo: escalas del 1 al 5. Es rápido y suficiente para la mayoría de empresas. A veces conviene expresarlo en dinero, para comparar con el costo de un control. Una forma clásica:

1. Pérdida por evento: cuánto cuesta cada vez que pasa.
2. Ocurrencias por año: cuántas veces se espera que pase en un año.
3. Pérdida anual esperada: el producto de las dos.

### Caso resuelto 2: ¿vale la pena el enlace de respaldo de La Ceiba?

1. Cada caída del enlace de La Ceiba en temporada deja la tienda medio día sin facturar en línea. Ventas perdidas y clientes que se van: unos 40 000 lempiras por evento.
2. El historial muestra unas 3 caídas al año en temporada.
3. Pérdida anual esperada: 40 000 por 3, 120 000 lempiras.
4. Con el respaldo por San Pedro Sula, la pérdida por evento baja a unos 5000 (el cambio de enlace tarda unos minutos): 15 000 al año.
5. Reducción: 105 000 lempiras al año. Si el enlace de respaldo cuesta 60 000 al año, conviene; si costara 150 000, no, y habría que buscar otra opción (por ejemplo, que la caja funcione fuera de línea y sincronice después).

Los números son estimaciones, y eso hay que decirlo; pero obligan a pensar y ayudan a la gerencia a decidir.

## Riesgo y los marcos públicos

1. NIST CSF 2.0 pone el riesgo en la función "Gobernar" (estrategia, apetito, roles) y en "Identificar" (activos y evaluación de riesgos).
2. NIST SP 800 30 explica cómo hacer la evaluación con detalle.
3. La familia ISO/IEC 27000 pide que los controles se elijan a partir de una evaluación de riesgos; el tema 04 explica cómo encaja la ISO/IEC 27002.
4. INCIBE tiene material en español pensado para pymes.

## Errores comunes

1. Analizar riesgos sin escalas acordadas: cada persona califica distinto.
2. Hacer el inventario de activos solo con equipos y olvidar la información y los procesos.
3. Calificar sin mirar los controles que ya existen.
4. Escenarios vagos como "hackeo".
5. Un registro de riesgos que se hace una vez y se archiva.
6. Aceptar riesgos sin firma ni dueño.
7. Comprar tecnología cara antes de los controles baratos que bajan más el riesgo.

## Preguntas de repaso

1. Nombrá los nueve pasos del proceso y qué sale de cada uno.
2. ¿Por qué las escalas de impacto se escriben en lempiras o días de operación?
3. Valorá en C, I y D el activo "sitio web con el catálogo de precios" y justificá.
4. En el registro del caso, ¿por qué en R5 baja el impacto y no la probabilidad?
5. ¿Qué diferencia hay entre transferir y mitigar? ¿Por qué un seguro no resuelve todo?
6. ¿Quién acepta un riesgo residual y por qué tiene que quedar por escrito?
7. Calculá la pérdida anual esperada de un evento de 25 000 lempiras que pasa 4 veces al año.
8. ¿Cada cuánto se revisa el registro de riesgos?

## Fuentes

1. [NIST SP 800 30 rev. 1, guía para evaluar riesgos](https://csrc.nist.gov/pubs/sp/800/30/r1/final) (en)
2. [NIST Cybersecurity Framework 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) (en, PDF)
3. [INCIBE, gestión de riesgos](https://www.incibe.es/empresas/que-te-interesa/gestion-riesgos) (es)
4. [Glosario del NIST](https://csrc.nist.gov/glossary) (en)
