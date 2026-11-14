# 05. Contraseñas y autenticación de varios factores

La mayoría de las intrusiones empiezan con una credencial robada, adivinada o reutilizada. Por eso la autenticación es el control con mejor relación entre costo y beneficio: una buena política de contraseñas y un segundo factor detienen una gran parte de los ataques que vimos en el tema 02. Y las reglas que muchos aprendimos ("cambiala cada 30 días", "una mayúscula, un número y un símbolo") resultaron ser poco útiles. En este tema vas a ver qué dice hoy la guía pública más usada, la NIST SP 800 63B, y por qué.

## Autenticación, autorización y los tres tipos de factores

1. Identificación: decir quién sos (el usuario).
2. Autenticación: demostrarlo.
3. Autorización: lo que podés hacer una vez que demostraste quién sos (los permisos).

Para demostrar quién sos hay tres tipos de factores:

| Tipo | Qué es | Ejemplos |
|---|---|---|
| Algo que sabés | Un secreto | Contraseña, PIN |
| Algo que tenés | Un objeto que solo vos tenés | Celular con una app de códigos, llave de seguridad física, tarjeta |
| Algo que sos | Una característica tuya | Huella, rostro |

Autenticación de varios factores (MFA, o doble factor cuando son dos) es usar factores de tipos distintos. Una contraseña y un PIN son dos cosas que sabés: no es MFA. Una contraseña y un código de una app del celular sí.

## Qué hace buena a una contraseña

Lo que más importa es el largo y que no sea predecible ni repetida. La NIST SP 800 63B en su revisión 4 (2025) pide, entre otras cosas:

1. Al menos 15 caracteres cuando la contraseña es el único factor, y al menos 8 cuando se usa junto con otro factor.
2. Permitir contraseñas largas, de al menos 64 caracteres, y aceptar espacios, para que se puedan usar frases.
3. No imponer reglas de composición (mayúsculas, números, símbolos obligatorios).
4. No obligar a cambiarla periódicamente; sí obligar a cambiarla si hay evidencia de que se comprometió.
5. Comparar las contraseñas nuevas contra una lista de contraseñas comunes, esperadas o filtradas, y rechazarlas.
6. No permitir pistas ni preguntas de seguridad del tipo "nombre de tu mascota".

### Por qué ya no se piden símbolos ni cambios cada mes

1. Las reglas de composición producen contraseñas predecibles: casi todos ponen la mayúscula al inicio y el número y el símbolo al final. "Guayabo2026!" cumple todas las reglas y está en cualquier lista de ataque.
2. El cambio obligatorio frecuente hace que la gente use variaciones mínimas ("Guayabo2026!" pasa a "Guayabo2027!") o las anote en un papel.
3. Lo que de verdad hace difícil adivinar una contraseña es el largo. Cada carácter extra multiplica las combinaciones.

### Frases de contraseña

Una forma práctica de tener contraseñas largas y fáciles de recordar es usar varias palabras al azar: "mango tráiler cuaderno lluvia ceiba". Son 33 caracteres, fáciles de escribir. Lo importante es que las palabras sean al azar y no una frase famosa o una canción.

### Caso resuelto 1: ¿cuál es mejor?

| Contraseña | Evaluación |
|---|---|
| `Guayabo2026!` | Mala. Nombre de la empresa más año más símbolo: es de las primeras que prueba un atacante |
| `P@ssw0rd` | Mala. Está en todas las listas de contraseñas comunes |
| `xK9#mQ2v` | Mediana. Al azar, pero de 8 caracteres; solo aceptable con un segundo factor |
| `mango tráiler cuaderno lluvia ceiba` | Buena. Larga, al azar, fácil de recordar |
| La misma contraseña buena en el correo y en una tienda en línea | Mala. Si la tienda se filtra, el correo cae |

## Gestores de contraseñas

Nadie puede recordar una contraseña larga y distinta para cada sitio. La solución es un gestor de contraseñas: un programa que genera y guarda contraseñas al azar, protegidas por una sola contraseña maestra muy fuerte (y idealmente un segundo factor). Así:

1. Cada sitio tiene una contraseña distinta, larga y al azar.
2. Solo hay que recordar una frase.
3. El gestor solo autocompleta la contraseña en el sitio correcto, lo que ayuda contra páginas falsas.

En una empresa, el gestor también sirve para compartir de forma controlada las pocas credenciales que no se pueden evitar compartir (por ejemplo, la de un equipo que no admite varios usuarios), con registro de quién las ve.

## Autenticación de varios factores

Si te roban la contraseña con un phishing o una filtración, el segundo factor detiene al atacante. No todos los segundos factores son igual de fuertes:

| Método | Fuerza | Comentario |
|---|---|---|
| Llave de seguridad física o llaves de acceso (passkeys) | Muy alta, resiste phishing | La llave verifica el sitio real: en una página falsa no funciona |
| App de autenticación con código que cambia cada 30 segundos | Alta | Un phishing muy bien hecho puede pedir el código en el momento |
| Notificación al celular para aprobar | Alta, con cuidado | Un atacante puede mandar muchas notificaciones hasta que la persona apruebe por cansancio. Conviene que muestre un número que hay que escribir |
| Código por SMS | Mejor que nada | Vulnerable a que alguien duplique la línea (cambio de SIM) |

Dónde activar doble factor primero en una empresa como Comercial El Guayabo:

1. Correo electrónico de todos.
2. Accesos remotos (VPN, escritorio remoto).
3. Cuentas de administrador de cualquier sistema.
4. Banca en línea y pagos.
5. Servicios en la nube con datos de la empresa.

## Contraseñas del lado del sistema

Quien administra o desarrolla un sistema también tiene responsabilidades:

1. Nunca guardar contraseñas en texto. Se guarda un hash hecho con un algoritmo diseñado para contraseñas, lento a propósito, con sal (un valor al azar por usuario). Así, si roban la base, no tienen las contraseñas.
2. Limitar los intentos fallidos (bloqueos temporales o demoras crecientes) para frenar la fuerza bruta.
3. Avisar de ingresos raros: desde otro país, a otra hora.
4. Cambiar todas las contraseñas de fábrica de routers, cámaras, impresoras y sistemas al instalarlos.
5. Cuentas de servicio (las que usan los programas para hablar entre sí) con contraseñas largas y únicas, guardadas en un lugar seguro, no en el código.

## Recuperación de cuentas

El proceso de "olvidé mi contraseña" es una puerta trasera si está mal hecho. Si para recuperar la cuenta del correo basta con contestar "¿en qué ciudad naciste?", la contraseña larga no sirve de nada. La recuperación debe pedir algo tan fuerte como el ingreso normal: un segundo factor registrado, o una verificación en persona con TI.

### Caso resuelto 2: política de contraseñas para Comercial El Guayabo

Con lo anterior, una política corta y realista:

1. Largo mínimo de 15 caracteres para cuentas sin segundo factor, y de 8 para cuentas con segundo factor. Se recomiendan frases de varias palabras.
2. Sin reglas obligatorias de símbolos ni mayúsculas.
3. El sistema rechaza contraseñas comunes, filtradas, o que contengan el nombre de la empresa o del usuario.
4. Cambio obligatorio solo si hay sospecha de compromiso.
5. Doble factor obligatorio en correo, acceso remoto, cuentas de administrador y banca.
6. Un usuario por persona. Prohibido compartir contraseñas; las pocas credenciales compartidas inevitables van en el gestor de la empresa.
7. Gestor de contraseñas provisto por la empresa para el personal administrativo y de TI.
8. Bloqueo temporal después de 10 intentos fallidos.
9. Contraseñas de fábrica cambiadas antes de conectar cualquier equipo.
10. Recuperación de cuenta solo con segundo factor o en persona con TI.

## Errores comunes

1. Exigir cambios cada 30 días y símbolos obligatorios, creyendo que eso hace más seguro.
2. Usar la misma contraseña en el trabajo y en sitios personales.
3. Considerar MFA a dos cosas que sabés.
4. Activar doble factor en el sistema de ventas y olvidarlo en el correo, que es por donde entran.
5. Guardar contraseñas en una hoja de cálculo sin cifrar o en un papel en el monitor.
6. Dejar la recuperación de cuenta con preguntas fáciles.
7. Guardar contraseñas en texto en una base de datos.

## Preguntas de repaso

1. ¿Qué diferencia hay entre identificación, autenticación y autorización?
2. ¿Por qué una contraseña y un PIN no son doble factor?
3. ¿Qué pide la NIST SP 800 63B rev. 4 sobre el largo de las contraseñas?
4. ¿Por qué ya no se recomiendan los cambios periódicos obligatorios?
5. ¿Cómo ayuda un gestor de contraseñas contra el phishing?
6. Ordená de más fuerte a menos fuerte: SMS, app de códigos, llave de seguridad física.
7. ¿Dónde activarías el doble factor primero en una empresa y por qué?
8. ¿Cómo debe guardar un sistema las contraseñas de sus usuarios?

## Fuentes

1. [NIST SP 800 63B rev. 4, autenticación y gestión de autenticadores](https://pages.nist.gov/800-63-4/sp800-63b.html) (en) y [su ficha en el CSRC](https://csrc.nist.gov/pubs/sp/800/63/b/4/final) (en)
2. [CISA, Secure Our World](https://www.cisa.gov/secure-our-world) (en), recomendaciones para usuarios sobre contraseñas, gestores y doble factor
3. [Have I Been Pwned](https://haveibeenpwned.com/) (en), para revisar si un correo aparece en filtraciones conocidas
4. [CIS Controls v8.1](https://www.cisecurity.org/controls/v8-1) (en), controles 5 y 6
