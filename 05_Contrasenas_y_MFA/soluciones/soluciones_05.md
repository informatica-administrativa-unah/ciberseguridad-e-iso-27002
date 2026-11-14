# Tema 05. Soluciones

## Ejercicio 1

| Contraseña | Evaluación |
|---|---|
| `Tegucigalpa2026` | Mala: ciudad más año, predecible aunque tenga 15 caracteres; debería rechazarla una lista de palabras esperadas |
| `Hn$2026!` | Mala: corta y con el patrón típico de "cumplir reglas" |
| `admin` | Pésima: es contraseña de fábrica |
| `cafe tortilla volcán ruta siete` | Buena: larga, palabras al azar |
| `Qw3rty!` | Mala: patrón de teclado con sustituciones conocidas, corta |

## Ejercicio 2

1. No: las dos son algo que sabés.
2. Sí: algo que sabés y algo que sos.
3. Sí: algo que tenés y algo que sabés.
4. Sí, aunque el SMS es el segundo factor más débil.
5. No.

## Caso 3

Falló el diseño de la política: reglas de composición y cambios frecuentes llevan a contraseñas predecibles y anotadas. Cambiaría a la política del caso resuelto 2: largo mínimo con frases, sin composición, sin cambios periódicos salvo compromiso, lista de contraseñas prohibidas, gestor de contraseñas y doble factor. Y una campaña para cambiar todas las contraseñas anotadas.

## Caso 4

Ataque de fatiga de notificaciones: el atacante ya tenía la contraseña y mandó notificaciones hasta lograr una aprobación. Falló el diseño del segundo factor (aprobación simple) y no hay alerta de muchos intentos. Mejora: notificaciones con número que hay que escribir, o llaves de seguridad; alerta a TI ante varios rechazos seguidos; capacitación ("si no estás iniciando sesión, nunca aprobés, y avisá"). Ahora: cambiar la contraseña, cerrar las sesiones abiertas y revisar qué se hizo con el correo.

## Caso 5

Además del sitio, el atacante tiene contraseñas en texto que muchos clientes repiten en su correo, su banco y otros servicios: puede usarlas en relleno de credenciales. Debió guardarse un hash con un algoritmo diseñado para contraseñas y con sal. Ahora: obligar a cambiar todas las contraseñas del sitio, avisar a los clientes que cambien esa contraseña donde la hayan repetido, y cumplir con lo que pida la ley de protección de datos que aplique.

## Caso 6

Tiene que funcionar el proceso de recuperación de cuentas: nunca se quita el doble factor ni se reinicia una contraseña por teléfono sin verificar la identidad por un canal confiable (por ejemplo, en persona, o llamando al número registrado y confirmando con otra persona autorizada). La urgencia y la autoridad son señales de ingeniería social. El técnico debe tener permiso explícito para decir que no.

## Caso 7

Falló el cambio de contraseñas de fábrica (configuración segura) y el inventario de equipos conectados. Qué hacer: cambiar la contraseña, revisar y quitar la regla de copia, averiguar qué documentos se mandaron, poner las impresoras en una red de equipos sin acceso desde cualquier PC y revisar las demás.

## Ejercicio 8

1. Correo: es por donde entran el phishing y el fraude de pagos.
2. Escritorio remoto del servidor: expuesto y con permisos altos; si no hace falta exponerlo, mejor quitarlo de internet y usar VPN con doble factor.
3. Cuenta de administrador del servidor: da control de todo.
4. Banca en línea: mueve dinero directamente (muchos bancos ya lo exigen).

Las cajas y el wifi de clientes quedan después: las cajas están en la red interna y usan cuentas de bajo privilegio, y el wifi de clientes no da acceso a nada interno si está bien separado.

## Ejercicio 9

Guía modelo:

1. Qué es: un programa que guarda todas tus contraseñas cifradas y te las completa en los sitios correctos.
2. Por qué: para que cada sitio tenga una contraseña larga y distinta sin tener que recordarlas; si un sitio se filtra, los demás siguen a salvo.
3. Contraseña maestra: una frase de cinco o seis palabras al azar, que no usés en ningún otro lado, y que no se anota en el escritorio. Con doble factor activado.
4. Cinco pasos: instalá el gestor que da la empresa; creá tu frase maestra y activá el doble factor; empezá por guardar el correo y el banco; cada vez que entrés a un sitio, guardalo y cambiá su contraseña por una generada; nunca compartás contraseñas por chat o correo: usá la función de compartir del gestor si hace falta.

## Ejercicio 10

```python
def es_aceptable(contrasena, lista_comunes, usuario):
    """Devuelve (True, "") o (False, motivo)."""
    if len(contrasena) < 15:
        return False, "tiene menos de 15 caracteres"
    baja = contrasena.lower()
    if baja in {c.lower() for c in lista_comunes}:
        return False, "es una contraseña común o filtrada"
    if usuario.lower() in baja or "guayabo" in baja:
        return False, "contiene el usuario o el nombre de la empresa"
    return True, ""


comunes = ["password1234567", "123456789012345", "contraseña123456"]
for prueba in ["Guayabo2026!", "password1234567", "kmendoza es mi usuario",
               "Tegucigalpa2026", "mango tráiler cuaderno lluvia ceiba"]:
    print(prueba, es_aceptable(prueba, comunes, "kmendoza"))
```

Resultado esperado: las dos primeras y la tercera se rechazan (corta, común, contiene el usuario); `Tegucigalpa2026` pasa estas reglas porque tiene 15 caracteres, lo que muestra por qué además hace falta una lista de palabras esperadas (ciudades, años) y no solo de contraseñas filtradas; la frase pasa.
