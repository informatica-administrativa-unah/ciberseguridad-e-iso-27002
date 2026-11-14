# Tema 04. Soluciones

La relación con los marcos es aproximada; puede haber otras respuestas válidas si se justifican.

## Caso 1

Falló la seguridad con proveedores y el control de accesos privilegiados. Grupos: organizacional (proveedores) y tecnológico (acceso privilegiado y autenticación). CIS 15 y 5 y 6. NIST CSF: Gobernar (proveedores) y Proteger. Qué haría: cuentas nominales para cada técnico del proveedor, acceso remoto habilitado solo cuando se pide y por tiempo limitado, doble factor, registro de sesiones revisado, y cláusulas de seguridad en el contrato.

## Caso 2

Falló la concientización desde el ingreso. Grupo: de personas. CIS 14. NIST CSF: Proteger. Qué haría: inducción de seguridad obligatoria en la primera semana (reglas básicas, cómo reconocer phishing, a quién avisar), y además filtro de correo como capa técnica. Respecto al incidente: aislar el equipo y seguir el plan de respuesta.

## Caso 3

Falló la eliminación o reutilización segura de equipos y medios. Grupo: físico. CIS 3 (protección de datos) y 1 (inventario, para saber qué sale). NIST CSF: Proteger. Qué haría: borrado seguro con una herramienta reconocida o destrucción del disco, registro de cada equipo dado de baja con la evidencia del borrado. Ahora: intentar recuperar los equipos o confirmar con la escuela que se borren.

## Caso 4

Falló la gestión de vulnerabilidades técnicas. Grupo: tecnológico. CIS 7. NIST CSF: Identificar y Proteger. Qué haría: aplicar la actualización (con respaldo previo y en ventana de mantenimiento), y definir un procedimiento: revisión mensual, plazos según gravedad, prioridad a lo expuesto a internet, y registro de lo aplicado.

## Caso 5

Fallaron los registros y la sincronización de la hora. Grupo: tecnológico. CIS 8. NIST CSF: Detectar. Qué haría: activar registros de ingresos y acciones administrativas en servidores y sistemas, guardarlos en un lugar donde un atacante no pueda borrarlos, sincronizar todos los equipos con un servidor de hora, y revisar los registros con alguna frecuencia.

## Caso 6

Falló el inventario de activos. Grupo: organizacional. CIS 1. NIST CSF: Identificar. Qué haría: inventario de todos los equipos conectados (un recorrido por las tiendas más un escaneo autorizado de la red), con dueño, ubicación y función, y revisión trimestral. Es el primer paso para todos los demás controles.

## Caso 7

Falló la protección física del área de equipos y de su entorno (la razón por la que la abren es la temperatura). Grupo: físico. CIS: pocos; NIST SP 800 53, familia PE. NIST CSF: Proteger. Qué haría: resolver la causa (ventilación o aire acondicionado), cerrar el cuarto con llave y que solo tenga llave la supervisora y TI.

## Caso 8

Falló la separación de ambientes (desarrollo, pruebas y producción) y la gestión de cambios. Grupo: tecnológico. CIS 16 (y 4). NIST CSF: Proteger. Qué haría: restaurar las ventas desde el respaldo, y crear un ambiente de pruebas con una copia de la base; ningún cambio se prueba en producción.

## Caso 9

| CIS | ¿Se aplica? | Justificación |
|---:|---|---|
| 1 | Sí | No se puede proteger lo que no se conoce |
| 2 | Sí | Hay software pirata y no autorizado en cajas |
| 3 | Sí | Datos personales de clientes y planilla |
| 4 | Sí | Equipos con configuración de fábrica |
| 5 | Sí | Cuentas de exempleados y compartidas (R3) |
| 6 | Sí | Doble factor en correo y acceso remoto (R1) |
| 7 | Sí | Servidor sin actualizaciones al día |
| 11 | Sí | Respaldos sin copia fuera del sitio (R1, R7) |
| 16 | Parcial | La aplicación de ventas es propia; aplicar prácticas básicas de desarrollo seguro, sin un programa formal |
| 18 | No por ahora | Empresa chica sin los controles básicos; una prueba de penetración tiene más valor cuando el IG1 está implementado. Se revisa en un año |

## Caso 10

Respuesta modelo: "No recomiendo buscar la certificación este año. La certificación exige un sistema de gestión completo, con documentación, auditorías internas y revisión por la dirección, que para una empresa de este tamaño consume mucho tiempo, y hoy la empresa tiene riesgos altos sin tratar: respaldos que no permiten recuperarse, cuentas de exempleados activas, sin doble factor. Recomiendo primero implementar el grupo IG1 de los CIS Controls empezando por los riesgos R1 a R3 del registro, que son baratos y bajan mucho el riesgo, y en paralelo ordenar la gestión de riesgos y las políticas con la lógica de la ISO/IEC 27001. Si en uno o dos años un cliente grande o un contrato pide el certificado, la empresa ya va a tener la mitad del camino hecho."
