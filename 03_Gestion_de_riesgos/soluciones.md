# Tema 03. Soluciones

## Ejercicio 1

| Activo | C | I | D | Por qué |
|---|---:|---:|---:|---|
| Sitio web con catálogo | 1 | 4 | 3 | Es público; un precio cambiado genera reclamos y pérdidas; si se cae se pierden consultas, no ventas directas |
| Cámaras de seguridad | 3 | 3 | 3 | Los videos muestran personas y movimientos; sirven de evidencia; si fallan se pierde vigilancia pero no se detiene la venta |
| Lista de precios especiales | 5 | 4 | 2 | La competencia pagaría por ella; un precio alterado afecta márgenes; si no está un día, se consulta después |
| Sistema de cierre de caja | 2 | 5 | 4 | Su exactitud es la base contra faltantes; sin él no se cierra la caja del día |

## Ejercicio 2

1. Que un atacante aproveche la falta de doble factor y una contraseña robada por phishing para entrar al correo de la contadora y desviar pagos a proveedores.
2. Que un empleado aproveche que no hay reglas de reenvío automático para mandar copia de todo su correo a una cuenta personal y se lleve información de clientes.
3. Que un ransomware entre por un adjunto que el filtro no detecta y cifre los archivos compartidos del equipo que lo abre.

## Caso 3

Riesgo no identificado: "Que un equipo personal no administrado, conectado a la red interna, introduzca malware que se propague a las carpetas compartidas y al servidor". Probabilidad 3, impacto 4: 12, medio. Tratamiento: mitigar con una política que prohíba conectar equipos personales a la red interna, control de acceso a la red (puertos del switch que solo aceptan equipos de la empresa), una red de invitados para equipos personales, y mejorar la laptop de la empresa (la causa práctica).

## Ejercicio 4

Sin doble factor ni capacitación, la probabilidad de que el ransomware entre sigue en 4. La copia en la nube con restauración probada baja el impacto a 3. Residual: 4 por 3, 12. Queda en medio: fuera de lo que la Gerencia acepta sin plan. Hacen falta los controles que bajan la probabilidad.

## Caso 5

Fallaron el tratamiento y la aceptación formal: un riesgo de nivel 12 (medio) requería un plan según el apetito definido, y si la Gerencia decidía aceptarlo, tenía que hacerlo por escrito, con dueño y fecha de revisión. "Nunca ha pasado" no reduce la probabilidad. Se debió separar el wifi de clientes en su propia VLAN, que es un control barato, o aceptar el riesgo formalmente sabiendo sus consecuencias.

## Ejercicio 6

1. Sin control: 2 por (25 000 más 50 000), 150 000 al año. Con cifrado: 2 por 25 000, 50 000, más 5000 del cifrado, 55 000. Ahorro de 95 000 al año: conviene.
2. Pérdida anual esperada: 150 000 entre 4, 37 500 al año. El control casi no cuesta: conviene claramente.

## Ejercicio 7

| Ref. | Escenario | Existentes | P | I | Nivel | Tratamiento | Nuevos | Dueño | Residual |
|---|---|---|---:|---:|---:|---|---|---|---:|
| S1 | Cuentas compartidas de caja impiden saber quién anula | Ninguno | 4 | 3 | 12 | Mitigar | Cuentas nominales, anulaciones con aprobación | Supervisora | 4 |
| S2 | Caída del enlace detiene la facturación en línea | Ninguno | 3 | 3 | 9 | Mitigar | Enlace de respaldo por La Ceiba | Jefe de Tecnología | 6 |
| S3 | Robo de la caja o del equipo de la tienda | Cámaras | 2 | 3 | 6 | Aceptar y transferir | Seguro | Gerencia | 6 |
| S4 | Phishing a la supervisora con acceso a reportes de ventas | Antivirus | 3 | 3 | 9 | Mitigar | Doble factor, capacitación | Jefe de Tecnología | 4 |
| S5 | Técnico falso entra al cuarto de equipos | Ninguno | 2 | 4 | 8 | Mitigar | Procedimiento de visitas, cuarto con llave | Supervisora | 4 |

## Caso 8

Confundió transferir con resolver: el seguro transfirió el costo de los equipos, pero no la pérdida de los datos ni las semanas sin facturar. Ese riesgo de disponibilidad se tenía que mitigar con respaldos fuera del sitio y un plan de recuperación. El seguro y los respaldos se complementan; ninguno reemplaza al otro.

## Ejercicio 9

> Aceptación de riesgo R8
>
> Riesgo: que el sistema de bodega, sin soporte del fabricante desde 2025, tenga una falla de seguridad que no se pueda corregir y que alguien en la red interna la aproveche para alterar las existencias. Nivel residual: 6 (bajo).
>
> Motivo de la aceptación: el reemplazo está presupuestado para el próximo año; el sistema solo es accesible desde la red interna y lo usan dos personas.
>
> Condiciones: el sistema se mantiene sin acceso desde internet ni desde el wifi; solo los dos usuarios de bodega y TI tienen cuenta; se respalda cada día; TI avisa a la Gerencia si se publica una falla grave del producto.
>
> Vigencia: hasta el 31 de diciembre del próximo año o hasta el reemplazo, lo que pase primero. Revisión: semestral, por el Jefe de Tecnología.
>
> Firma: Gerencia General. Fecha.

## Ejercicio 10

| Indicador | Cómo se mide | Alerta |
|---|---|---|
| Cuentas de exempleados activas | Cruce mensual personal contra usuarios | Cualquier valor mayor que cero |
| Respaldos fallidos sin atender | Registro del servicio de respaldos, revisión semanal | Más de un fallo sin acción en la semana, o cualquier base no incluida |
| Personas que caen en una prueba de phishing | Prueba trimestral autorizada por la Gerencia | Más del 10 % hace clic, o alguien entrega su contraseña |
