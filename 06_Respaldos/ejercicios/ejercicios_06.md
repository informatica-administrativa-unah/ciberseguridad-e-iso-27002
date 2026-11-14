# Tema 06. Ejercicios

Para los casos: ¿qué control de respaldo falló? y ¿qué harías ahora y para que no se repita?

## Ejercicio 1

Definí con la gerencia (inventá respuestas razonables) el RPO y el RTO del correo, del sitio web con el catálogo y de las cámaras de seguridad. Justificá.

## Ejercicio 2

Con respaldo completo el domingo e incrementales de lunes a sábado, el servidor falla el viernes a las 10 de la mañana. ¿Qué respaldos necesitás para restaurar y qué datos se pierden? Repetí la pregunta si los respaldos fueran diferenciales.

## Caso 3

Pasó esto: un ransomware cifró el servidor y también el NAS de respaldos, porque el NAS estaba en la misma red y se accedía con la cuenta de administrador del dominio.

## Caso 4

Pasó esto: la empresa restauró la base de planilla después de una falla, pero el sistema no arrancó porque nadie tenía el instalador de la versión que se usaba ni la llave de licencia.

## Caso 5

Pasó esto: el técnico copiaba cada noche el archivo de la base de ventas mientras el sistema seguía abierto en las cajas de La Ceiba (que trabajan hasta tarde). Cuando hizo falta restaurar, la copia estaba dañada.

## Caso 6

Pasó esto: un vendedor borró por error una carpeta compartida con las cotizaciones de seis meses. El respaldo existe, pero tarda cuatro horas en encontrar el archivo porque todo está en un único respaldo completo de 300 GB por semana.

## Ejercicio 7

Calculá si se cumple un RTO de 6 horas: base de 80 GB, enlace de 50 megabits por segundo, restauración en el servidor de 1 hora y verificación de 30 minutos. Si no se cumple, proponé dos soluciones.

## Ejercicio 8

Escribí el acta de una prueba de restauración (inventá datos coherentes) con todo lo que tiene que tener.

## Ejercicio 9

Escribí el procedimiento de respaldos de Comercial El Guayabo en una página, con responsable, qué se respalda, cuándo, dónde, cómo se revisa y cada cuánto se prueba.

## Ejercicio 10

Con Python y la biblioteca estándar, escribí un script que haga un respaldo consistente de la base `empresa.db` del curso de SQL usando `sqlite3.Connection.backup`, le ponga la fecha y hora en el nombre, y compruebe después que la copia abre y tiene la misma cantidad de filas en `ventas`.
