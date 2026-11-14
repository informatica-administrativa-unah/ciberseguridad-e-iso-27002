"""Revisa una contraseña contra reglas inspiradas en NIST SP 800 63B rev. 4.

Uso:
    python 05_Contrasenas_y_MFA/ejemplos/01_revisar_contrasena.py --usuario kmendoza
    (te pide la contraseña sin mostrarla en pantalla)

Reglas que revisa:
    1. Largo mínimo de 15 caracteres (o 8 si la cuenta usa doble factor: --con-doble-factor).
    2. Que no esté en una lista de contraseñas comunes (la de abajo es solo una muestra;
       en una empresa se usa una lista mucho más grande).
    3. Que no contenga el usuario ni palabras esperadas para esta empresa.

No guarda ni manda nada. Solo usa la biblioteca estándar.
"""

import argparse
import getpass
import sys

COMUNES = {
    "123456789012345", "password1234567", "contraseña12345", "qwertyuiopasdfg",
    "000000000000000", "111111111111111", "iloveyou1234567", "administrador123",
}
ESPERADAS = ["guayabo", "tegucigalpa", "honduras", "ceiba", "sanpedro", "2025", "2026", "2027"]


def revisar(contrasena, usuario, minimo):
    problemas = []
    if len(contrasena) < minimo:
        problemas.append(f"tiene {len(contrasena)} caracteres y el mínimo es {minimo}")
    baja = contrasena.lower()
    if baja in COMUNES:
        problemas.append("es una contraseña común")
    if usuario and usuario.lower() in baja:
        problemas.append("contiene tu usuario")
    encontradas = [p for p in ESPERADAS if p in baja.replace(" ", "")]
    if encontradas:
        problemas.append("contiene palabras fáciles de adivinar: " + ", ".join(encontradas))
    return problemas


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--usuario", default="")
    ap.add_argument("--con-doble-factor", action="store_true")
    a = ap.parse_args()
    contrasena = getpass.getpass("Contraseña a revisar (no se muestra): ")
    problemas = revisar(contrasena, a.usuario, 8 if a.con_doble_factor else 15)
    if problemas:
        print("No la usés:")
        for p in problemas:
            print(f"  {p}")
        return 1
    print("Pasa estas reglas. Recordá: única para este sitio y, si se puede, con doble factor.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
