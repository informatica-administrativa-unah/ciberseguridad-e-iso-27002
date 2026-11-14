"""Hace un respaldo consistente de una base SQLite y prueba que se puede restaurar.

Uso, desde la carpeta del curso sql-de-cero-a-avanzado después de python datos/crear_bd.py:
    python RUTA/01_respaldo_y_prueba_sqlite.py empresa.db respaldos/

Pasos:
    1. Copia la base con la API de respaldo de sqlite3 (sirve aunque la base esté abierta).
    2. "Restaura" la copia en memoria y compara la cantidad de filas de cada tabla con el original.
    3. Escribe una línea en respaldos/bitacora.txt con la fecha, el archivo y el resultado.

Es un ejemplo para entender el ciclo respaldo, verificación y registro. Una empresa usa una
herramienta de respaldo de verdad y guarda una copia fuera del sitio.
Solo usa la biblioteca estándar.
"""

import datetime
import pathlib
import sqlite3
import sys


def conteos(con):
    tablas = [t for (t,) in con.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
    return {t: con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0] for t in tablas}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    origen = pathlib.Path(sys.argv[1])
    carpeta = pathlib.Path(sys.argv[2])
    carpeta.mkdir(parents=True, exist_ok=True)
    ahora = datetime.datetime.now()
    destino = carpeta / f"{origen.stem}_{ahora:%Y%m%d_%H%M%S}.db"

    fuente = sqlite3.connect(origen)
    copia = sqlite3.connect(destino)
    fuente.backup(copia)
    copia.close()

    prueba = sqlite3.connect(":memory:")
    guardada = sqlite3.connect(destino)
    guardada.backup(prueba)
    guardada.close()
    antes, despues = conteos(fuente), conteos(prueba)
    fuente.close()
    prueba.close()

    bien = antes == despues
    for tabla in antes:
        marca = "igual" if antes[tabla] == despues.get(tabla) else "DISTINTO"
        print(f"  {tabla:<16} {antes[tabla]:>5} {despues.get(tabla, 0):>5}  {marca}")
    resultado = "restauración verificada" if bien else "LA COPIA NO COINCIDE"
    print(f"{destino}: {resultado}")
    with open(carpeta / "bitacora.txt", "a", encoding="utf-8") as b:
        b.write(f"{ahora:%Y-%m-%d %H:%M:%S}\t{destino.name}\t{resultado}\n")
    return 0 if bien else 1


if __name__ == "__main__":
    sys.exit(main())
