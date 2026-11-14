# Tema 06. Soluciones

## Ejercicio 1

| Sistema | RPO | RTO | Por qué |
|---|---|---|---|
| Correo | Unas horas | 1 día | Ahí están pedidos y conversaciones con clientes; un día sin correo se aguanta usando el teléfono |
| Sitio web con catálogo | 1 semana (cambia poco) | 2 días | Es informativo; no se vende en línea |
| Cámaras | 1 día de grabación | 1 día | Sirven como evidencia; si se pierde un día, se pierde la evidencia de ese día |

## Ejercicio 2

Incrementales: hacen falta el completo del domingo y los incrementales de lunes a jueves, en orden. Se pierde lo del viernes hasta las 10. Diferenciales: el completo del domingo y el diferencial del jueves en la noche. Se pierde lo mismo.

## Caso 3

Falló el aislamiento de la copia: estaba en la misma red y con las mismas credenciales que el atacante consiguió. Ahora: buscar cualquier copia fuera del sitio, no conectar nada sin limpiar antes, activar la respuesta a incidentes. Para que no se repita: una copia desconectada o inmutable, credenciales del respaldo separadas de las del dominio y con doble factor.

## Caso 4

Faltó respaldar el software y las licencias, y la documentación de restauración. Ahora: pedir al proveedor el instalador y la licencia. Para que no se repita: guardar instaladores de las versiones en uso y las licencias junto con los respaldos, y que la prueba de restauración sea del sistema funcionando, no solo del archivo.

## Caso 5

Falló el método: copiar el archivo de una base en uso puede dejarla inconsistente. Para que no se repita: usar la herramienta de respaldo del motor (que hace una copia consistente) o detener el sistema durante el respaldo, y probar la restauración para detectarlo a tiempo.

## Caso 6

El respaldo cumple el RPO pero no sirve para el RTO de recuperaciones chicas. Para que no se repita: respaldos diarios incrementales de los documentos, versiones anteriores de archivos habilitadas en la carpeta compartida (para que el propio usuario o el técnico recupere en minutos), y una papelera con retención.

## Ejercicio 7

80 GB son 640 gigabits. A 0,05 gigabits por segundo: 12 800 segundos, unas 3,6 horas a velocidad teórica; contando el doble por ser realistas, unas 7 horas. Más 1 hora de restauración y 30 minutos de verificación: entre 5 y 8,5 horas. En el caso realista no se cumple. Soluciones: mantener una copia local reciente para restaurar rápido y usar la nube solo si se pierde el local; o contratar en la nube la opción de restaurar el sistema allí mismo; o ampliar el enlace.

## Ejercicio 8

> Acta de prueba de restauración
>
> Fecha: 18 de enero de 2027. Responsable: técnico de soporte. Testigo: Jefe de Tecnología.
> Sistema: ventas e inventario. Copia usada: respaldo en la nube del 17 de enero a las 23:00.
> Destino: equipo de prueba, sin conexión a producción.
> Tiempos: descarga 48 minutos; restauración 35 minutos; verificación 30 minutos. Total: 1 hora 53 minutos. RTO: 8 horas. Cumple.
> Verificación: el sistema arrancó; 64 ventas y 167 líneas de detalle, igual que producción al cierre del 17; se abrió una factura de La Ceiba al azar y coincide.
> Problemas: ninguno.
> Próxima prueba: abril de 2027, planilla.
> Firmas.

## Ejercicio 9

Procedimiento modelo:

1. Responsable: técnico de soporte. Supervisa: Jefe de Tecnología.
2. Qué se respalda: bases de ventas, inventario y planilla; carpetas compartidas; configuraciones de routers y switches; instaladores y licencias. La lista vive en un anexo y se revisa cada mes contra el inventario de sistemas.
3. Cuándo: completo los domingos a las 23:00, incremental de lunes a sábado a las 23:00; en diciembre, uno extra de ventas a las 13:00. Configuraciones de red después de cada cambio.
4. Dónde: disco local del servidor y copia diaria a la nube con versiones e inmutabilidad de 30 días.
5. Cómo se revisa: el técnico revisa cada mañana el resultado; si falla, lo repite ese día y lo anota. El Jefe de Tecnología revisa el resumen cada lunes.
6. Pruebas: restauración trimestral de un sistema crítico desde la nube, con acta; anual del servidor completo.
7. Cambios: toda base o sistema nuevo se agrega al respaldo antes de entrar en producción.
8. Las credenciales del servicio en la nube tienen doble factor y no son las del dominio.

## Ejercicio 10

```python
"""Respaldo consistente de empresa.db con la API de respaldo de sqlite3."""

import datetime
import pathlib
import sqlite3
import sys

origen = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "empresa.db")
destino = origen.with_name(f"{origen.stem}_{datetime.datetime.now():%Y%m%d_%H%M%S}.db")

with sqlite3.connect(origen) as fuente, sqlite3.connect(destino) as copia:
    fuente.backup(copia)

with sqlite3.connect(origen) as a, sqlite3.connect(destino) as b:
    n_origen = a.execute("SELECT COUNT(*) FROM ventas").fetchone()[0]
    n_copia = b.execute("SELECT COUNT(*) FROM ventas").fetchone()[0]

print(f"Copia: {destino}")
print("Verificación:", "bien" if n_origen == n_copia else "NO coincide", f"({n_origen} y {n_copia} ventas)")
```

Se corre desde la carpeta del curso de SQL, después de `python datos/crear_bd.py`. Fijate que `backup` funciona aunque la base esté abierta en otro programa, porque copia de forma consistente.
