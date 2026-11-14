# 01. Principios de la seguridad de la información

Cuando alguien dice "seguridad informática" piensa en antivirus, hackers y contraseñas. Pero la pregunta de fondo es más simple: ¿qué tiene que pasar con la información para que la empresa pueda confiar en ella? La respuesta clásica tiene tres partes, la tríada CID: confidencialidad, integridad y disponibilidad. Todo lo demás del curso (amenazas, riesgos, controles, contraseñas, respaldos, incidentes) se entiende mejor si sabés cuál de las tres está en juego.

## Seguridad de la información y ciberseguridad

Los dos términos se usan casi como sinónimos, pero hay un matiz:

1. Seguridad de la información: proteger la información en cualquier forma: en un servidor, en un papel, en la cabeza de un empleado, en una conversación.
2. Ciberseguridad: proteger los sistemas, redes y datos digitales contra ataques que vienen por medios digitales.

Una planilla impresa olvidada en una fotocopiadora es un problema de seguridad de la información aunque no tenga nada de ciber. En este repo usamos los dos, y la norma ISO/IEC 27002 que vemos en el tema 04 habla de seguridad de la información en sentido amplio.

## Confidencialidad

Que la información solo la conozcan las personas, procesos o sistemas autorizados.

Qué la rompe: un correo con la planilla mandado al destinatario equivocado, una laptop robada sin cifrar, un empleado que consulta datos de clientes por curiosidad, un atacante que entra al servidor, una conversación de trabajo en un bus.

Con qué se protege: control de acceso (cada quien ve solo lo que necesita), cifrado de discos y de comunicaciones, clasificación de la información, acuerdos de confidencialidad, capacitación.

Ejemplo en Comercial El Guayabo: los salarios de la tabla de planilla solo los deberían ver RR. HH., contabilidad y la gerencia. Si cualquier usuario del sistema puede ver la planilla, se rompe la confidencialidad aunque nadie lo haya hecho todavía.

## Integridad

Que la información sea exacta y completa, y que solo se modifique por quien está autorizado y de la forma autorizada.

Qué la rompe: alguien cambia el precio de un producto sin permiso, un error de programación calcula mal el ISV, una venta queda registrada a medias porque se cayó la conexión, un ransomware cifra los archivos, un atacante cambia el número de cuenta en un correo de pago a proveedor.

Con qué se protege: permisos, validaciones en los sistemas (los `CHECK` y las llaves del curso de SQL), transacciones, registros de quién cambió qué, firmas digitales, sumas de verificación (hashes), control de cambios, segregación de funciones.

Ejemplo: en el curso de SQL viste que una venta y la rebaja del inventario van en una sola transacción. Eso es un control de integridad: o pasan las dos cosas, o ninguna.

## Disponibilidad

Que la información y los sistemas estén accesibles cuando las personas autorizadas los necesitan.

Qué la rompe: falla de un disco, corte de energía, caída del enlace de internet, un ataque de denegación de servicio, un ransomware, un error al aplicar un cambio, un incendio.

Con qué se protege: respaldos probados, redundancia (dos discos, dos enlaces), UPS y planta eléctrica, mantenimiento, monitoreo, planes de continuidad.

Ejemplo: el día que falló el disco de La Ceiba se perdieron las ventas de ese día. La información existía hasta que dejó de estar disponible, y no había respaldo para recuperarla.

## Las tres juntas y en tensión

Muchas veces mejorar una afecta a otra:

1. Cifrar todo mejora la confidencialidad, pero si se pierde la llave, la información deja de estar disponible.
2. Pedir tres aprobaciones para cada cambio mejora la integridad, pero si en una emergencia nadie aprueba, el sistema no vuelve a tiempo.
3. Hacer copias de todo en muchos lugares mejora la disponibilidad, pero cada copia es un lugar más por donde se puede filtrar.

La seguridad no es maximizar las tres, sino encontrar el equilibrio que necesita cada activo. Para la planilla, la confidencialidad pesa mucho. Para el catálogo público del sitio web, la confidencialidad no importa (es público) pero la integridad sí (que nadie cambie los precios).

### Caso resuelto 1: ¿qué principio se afectó?

| Situación | Principio afectado | Por qué |
|---|---|---|
| Una cajera ve por error la lista de salarios porque quedó abierta en una carpeta compartida | Confidencialidad | Alguien no autorizado conoció información |
| Un vendedor cambia el precio de una laptop en el sistema para hacerle un favor a un amigo | Integridad | Se modificó información sin autorización |
| El servidor se apaga por un corte de luz y no hay UPS: tres horas sin facturar | Disponibilidad | El sistema no estaba cuando se necesitaba |
| Un ransomware cifra el servidor y los atacantes amenazan con publicar los datos de clientes | Las tres | No se puede usar (disponibilidad), los archivos fueron alterados (integridad) y los datos pueden publicarse (confidencialidad) |
| Un proveedor recibe un correo falso que cambia el número de cuenta donde la empresa le paga | Integridad | La información de pago se alteró, y el dinero va a otra cuenta |

## Otros principios que completan la tríada

| Principio | Qué significa | Ejemplo |
|---|---|---|
| Autenticidad | Saber que algo o alguien es quien dice ser | Comprobar que el correo del banco viene del banco |
| No repudio | Que quien hizo algo no pueda negar que lo hizo | Firma electrónica de una factura; registro de quién aprobó un pago |
| Trazabilidad | Poder reconstruir quién hizo qué y cuándo | Registros del sistema con usuario, fecha y acción |
| Privacidad | Tratar los datos personales con respeto y según la ley | Pedir solo los datos del cliente que se necesitan |

Fijate que las cuentas compartidas ("caja1") rompen la trazabilidad y el no repudio, aunque no rompan directamente la confidencialidad.

## Principios de diseño que vas a usar siempre

Además de lo que se protege, hay principios sobre cómo se protege:

1. Mínimo privilegio: cada persona y cada sistema tiene solo los permisos que necesita para su trabajo, ni uno más. Una vendedora no necesita poder ajustar inventario.
2. Necesidad de saber: aunque alguien tenga un cargo alto, solo accede a la información que necesita para su tarea.
3. Defensa en profundidad: varias capas de protección, para que si una falla las otras sigan. Firewall, más contraseñas, más doble factor, más respaldos, más capacitación. Ninguna sola alcanza.
4. Segregación de funciones: ninguna persona controla sola todas las partes de una operación sensible (tema 05 del repo de auditoría).
5. Seguro por defecto: los sistemas se entregan con la configuración más segura y se abren solo los permisos necesarios. Un router con la contraseña de fábrica no es seguro por defecto.
6. Falla segura: si algo falla, que falle cerrado. Si el sistema que valida descuentos no responde, mejor que no deje aplicar descuentos a que deje aplicar cualquiera.
7. Simplicidad: lo complicado es difícil de revisar y fácil de configurar mal.

### Caso resuelto 2: defensa en profundidad en el correo

Un atacante manda a contabilidad un correo que parece de un proveedor, con un enlace a una página falsa para robar la contraseña. Capas que podrían pararlo:

1. Filtro de correo: detecta el remitente falso y lo manda a correo no deseado.
2. Capacitación: la contadora reconoce las señales y no hace clic.
3. Navegador o DNS con filtro: bloquea el sitio falso conocido.
4. Doble factor: aunque la contadora escriba su contraseña, el atacante no tiene el segundo factor.
5. Registros y alertas: un inicio de sesión desde otro país dispara una alerta.
6. Procedimiento de pagos: cualquier cambio de cuenta bancaria de un proveedor se confirma por teléfono al número que ya estaba registrado.

Si falla una capa, la siguiente puede detenerlo. Por eso no se elige "capacitación o tecnología": se ponen las dos.

## Errores comunes

1. Pensar que seguridad es solo confidencialidad. La caída de un sistema o un dato alterado también son problemas de seguridad.
2. Confiar en un solo control: "tenemos antivirus, estamos protegidos".
3. Dar permisos de más "por si acaso".
4. Confundir autenticación (quién sos) con autorización (qué podés hacer).
5. Olvidar la información en papel y en conversaciones.
6. Proteger todo igual, sin pensar qué principio pesa más para cada activo.

## Preguntas de repaso

1. Definí con tus palabras confidencialidad, integridad y disponibilidad, con un ejemplo de Comercial El Guayabo para cada una.
2. ¿Qué diferencia hay entre seguridad de la información y ciberseguridad?
3. Dá un ejemplo de tensión entre dos principios de la tríada.
4. ¿Por qué un ransomware afecta a los tres principios?
5. ¿Qué rompe una cuenta compartida y por qué?
6. Explicá mínimo privilegio y necesidad de saber. ¿En qué se diferencian?
7. Diseñá tres capas de defensa en profundidad para proteger la planilla.
8. ¿Qué significa que un sistema falle de forma segura? Dá un ejemplo.

## Fuentes

1. [NIST SP 800 12 rev. 1, introducción a la seguridad de la información](https://csrc.nist.gov/pubs/sp/800/12/r1/final) (en)
2. [Glosario del NIST](https://csrc.nist.gov/glossary) (en): definiciones de confidencialidad, integridad, disponibilidad y mínimo privilegio
3. [INCIBE, sección para empresas](https://www.incibe.es/empresas) (es)
