# 02. Amenazas comunes

Para defender algo hay que saber de qué. La mayoría de los incidentes que sufren las empresas medianas y pequeñas no vienen de ataques sofisticados hechos a la medida, sino de unas pocas amenazas que se repiten: un correo engañoso, una contraseña reutilizada, un programa sin actualizar, un error humano. Este tema las recorre una por una, con cómo funcionan, cómo se reconocen y qué las detiene.

## Quién ataca y por qué

| Actor | Qué busca | Ejemplo |
|---|---|---|
| Criminales | Dinero: rescates, fraudes, venta de datos | Ransomware, fraude con facturas falsas |
| Personas internas | Dinero, venganza, o simplemente un error | Un cajero que anula ventas; un empleado que borra archivos al irse; alguien que manda un correo al destinatario equivocado |
| Activistas | Hacer ruido por una causa | Cambiar la portada de un sitio web |
| Grupos con apoyo estatal | Espionaje, sabotaje | Rara vez van tras una tienda, pero sí tras sus proveedores grandes |
| Oportunistas | Lo que encuentren | Programas que barren internet buscando equipos con fallas conocidas |

La mayoría de los ataques a empresas como Comercial El Guayabo son oportunistas y automatizados: nadie eligió a la empresa, simplemente tenía la puerta abierta.

## Ingeniería social y phishing

La ingeniería social es engañar a una persona para que haga algo que no debería: dar su contraseña, abrir un archivo, hacer una transferencia. Es la puerta de entrada más común porque es más fácil engañar a alguien que romper un sistema.

### Las variantes

| Variante | Por dónde | Cómo funciona |
|---|---|---|
| Phishing | Correo | Mensaje masivo que imita a un banco, una paquetería o un servicio, con un enlace a una página falsa o un adjunto malicioso |
| Phishing dirigido | Correo | Hecho a la medida de una persona, con datos reales (su jefe, un proveedor de verdad) |
| Fraude del correo corporativo | Correo | Se hace pasar por un ejecutivo o un proveedor para pedir una transferencia o el cambio de una cuenta bancaria |
| Smishing | SMS o mensajería | "Su paquete está retenido, pague aquí" |
| Vishing | Llamada | "Le llamo del banco, para proteger su cuenta dígame el código que le llegó" |
| Pretexto | En persona o por teléfono | Alguien se presenta como técnico del proveedor de internet para entrar a la sala de servidores |

### Señales para reconocer un phishing

1. Urgencia o miedo: "su cuenta será bloqueada hoy", "pago vencido".
2. Remitente raro: el nombre dice "Banco" pero la dirección es de otro dominio, o un dominio parecido (`guayab0.example`, con un cero).
3. Enlaces que no van a donde dicen: al pasar el mouse por encima, la dirección real es otra.
4. Pedidos fuera de lo normal: un gerente que nunca escribe por correo pide una transferencia "confidencial y urgente".
5. Adjuntos inesperados, sobre todo comprimidos, documentos que piden "habilitar contenido" o archivos con doble extensión.
6. Pedidos de contraseñas o códigos. Ningún banco ni el área de TI te pide tu contraseña o el código que te llegó por SMS.

### Caso resuelto 1: el cambio de cuenta del proveedor

La contadora de Comercial El Guayabo recibe un correo del proveedor de papel, con su logo, su firma y el hilo de conversaciones anteriores. Dice que cambiaron de banco y da una cuenta nueva para el pago de 85 000 lempiras que vence mañana.

Lo que pasó probablemente: el correo del proveedor fue comprometido (alguien le robó la contraseña), y el atacante leyó las conversaciones y esperó un pago grande. Por eso todo parece real.

Lo que lo detiene no es la tecnología de Comercial El Guayabo, que no puede ver nada raro, sino un procedimiento: todo cambio de cuenta bancaria de un proveedor se confirma por teléfono, al número que ya estaba registrado antes del correo, nunca al que viene en el correo. Este es uno de los fraudes que más dinero cuesta a las empresas, y el control que lo para es una llamada.

## Malware

Programa malicioso. Los tipos más comunes:

| Tipo | Qué hace |
|---|---|
| Virus | Se pega a otros archivos y se propaga cuando se ejecutan |
| Gusano | Se propaga solo por la red aprovechando fallas, sin que nadie lo ejecute |
| Troyano | Se hace pasar por un programa útil (un "activador" de Office pirata, un juego) y abre la puerta |
| Ransomware | Cifra los archivos y pide un rescate. Las versiones actuales además roban los datos antes y amenazan con publicarlos |
| Robadores de información | Roban contraseñas guardadas en el navegador, sesiones abiertas y billeteras |
| Programas espía y registradores de teclas | Registran lo que el usuario hace o escribe |
| Botnets | Convierten el equipo en parte de una red de equipos controlados para otros ataques |

Cómo entra: adjuntos y enlaces de phishing, programas piratas, memorias USB, fallas sin actualizar en equipos expuestos a internet, accesos remotos con contraseñas débiles.

### El ransomware, paso a paso

Es la amenaza más dañina para una empresa mediana, así que conviene entender cómo suele pasar:

1. Entrada: un phishing, una contraseña de escritorio remoto adivinada, o una falla en un equipo expuesto.
2. Se queda: instala una forma de volver a entrar.
3. Se mueve: busca credenciales de administrador y salta a otros equipos y al servidor.
4. Roba: copia datos para extorsionar.
5. Destruye los respaldos que encuentra en la red.
6. Cifra todo, normalmente de noche o en un fin de semana.
7. Pide el rescate.

Cada paso es una oportunidad de detenerlo: filtro de correo y doble factor (1), antivirus y monitoreo (2 y 3), mínimo privilegio y segmentación de red (3), respaldos desconectados (5 y 7). Pagar no garantiza recuperar los datos ni que no los publiquen, y financia el siguiente ataque. Las autoridades de varios países recomiendan no pagar y prepararse para no tener que hacerlo.

## Ataques a contraseñas

1. Fuerza bruta: probar combinaciones hasta acertar. Funciona contra contraseñas cortas.
2. Diccionario y contraseñas comunes: probar "Guayabo2026", "123456", "Password1". Funciona sorprendentemente seguido.
3. Relleno de credenciales: usar usuarios y contraseñas filtrados de otro sitio, porque la gente repite la misma. Si tu contraseña del correo personal se filtró y es igual a la del trabajo, ya está comprometida.
4. Robo: phishing, robadores de información, o la contraseña escrita en un papel.

El tema 05 cubre cómo defenderse: contraseñas largas, únicas, gestor de contraseñas y doble factor.

## Vulnerabilidades sin corregir

Una vulnerabilidad es una falla en un programa que permite hacer algo que no debería. Cuando se publica, el fabricante saca una actualización, y en cuestión de días aparecen programas que barren internet buscando equipos que no la aplicaron. Los equipos más expuestos son los que dan a internet: el router, el acceso remoto, el sitio web, el correo.

Las vulnerabilidades públicas se identifican con un código CVE, y existen catálogos públicos de las que se están explotando activamente. La defensa es tener un inventario de qué hay (no se actualiza lo que no se sabe que existe), aplicar actualizaciones con un plazo definido y priorizar lo expuesto a internet.

## Errores de configuración

Muchos incidentes no requieren ninguna falla del programa, solo una mala configuración:

1. Contraseña de fábrica en el router o en las cámaras.
2. Carpeta compartida con permiso para "todos".
3. Base de datos o almacenamiento en la nube abierto a internet sin contraseña.
4. Wifi de clientes en la misma red que las cajas.
5. Escritorio remoto expuesto a internet.

Por eso existen guías de configuración segura, como los CIS Benchmarks, y por eso un control importante es revisar la configuración, no solo instalar.

## Amenazas internas

No todo viene de afuera. Las personas de adentro tienen acceso legítimo, y eso las hace peligrosas cuando cometen errores o cuando deciden hacer daño:

1. Errores: el correo al destinatario equivocado, el archivo borrado, el cambio mal hecho. Son los más frecuentes.
2. Abuso: consultar datos de clientes por curiosidad, llevarse la base de clientes al irse a la competencia.
3. Fraude: anular ventas para quedarse con el efectivo, crear proveedores falsos.

Los controles son los del repo de auditoría: mínimo privilegio, segregación de funciones, registros revisados, bajas a tiempo.

## Otras amenazas

| Amenaza | Ejemplo | Control principal |
|---|---|---|
| Pérdida o robo de equipos | Laptop olvidada en un taxi | Cifrado de disco, borrado remoto |
| Ataques a aplicaciones web | Inyección SQL en el formulario del sitio | Desarrollo seguro, la lista OWASP Top 10 como guía |
| Denegación de servicio | Saturar el sitio web para que no responda | Protección del proveedor, plan de contingencia |
| Cadena de suministro | Un proveedor de software comprometido distribuye una actualización con malware | Elegir proveedores con buenas prácticas, mínimo privilegio para sus accesos |
| Físicas y ambientales | Incendio, inundación, corte de energía | UPS, extintor, respaldos fuera del sitio |

## Cómo se describen los ataques: MITRE ATT&CK

MITRE ATT&CK es una base de conocimiento pública que ordena las técnicas que usan los atacantes en etapas (acceso inicial, ejecución, persistencia, movimiento lateral, exfiltración, impacto, y otras). Sirve para hablar con precisión y para revisar si tus controles cubren cada etapa. No hace falta memorizarla, pero conviene saber que existe.

## Errores comunes

1. Creer que "a nosotros no nos van a atacar porque somos chicos". La mayoría de los ataques son automáticos y no eligen víctima.
2. Pensar que el antivirus detiene todo.
3. Confiar en un correo porque trae logo, firma y el hilo de conversaciones reales.
4. Olvidar las amenazas internas y los errores.
5. Actualizar las PC y olvidar el router, las cámaras y el servidor.
6. Pagar un rescate creyendo que con eso termina el problema.

## Preguntas de repaso

1. ¿Por qué la ingeniería social es la puerta de entrada más común?
2. Nombrá seis señales de un phishing.
3. ¿Qué control detiene el fraude de cambio de cuenta del proveedor y por qué la tecnología sola no alcanza?
4. Explicá los pasos típicos de un ransomware y un control para cada uno.
5. ¿Qué es el relleno de credenciales y por qué funciona?
6. ¿Por qué hay que priorizar las actualizaciones de los equipos expuestos a internet?
7. Dá tres ejemplos de errores de configuración que causan incidentes.
8. ¿Qué es MITRE ATT&CK y para qué sirve?

## Fuentes

1. [CISA, guía contra el phishing](https://www.cisa.gov/resources-tools/resources/phishing-guidance-stopping-attack-cycle-phase-one) (en)
2. [CISA, Stop Ransomware](https://www.cisa.gov/stopransomware) (en)
3. [MITRE ATT&CK](https://attack.mitre.org/) (en)
4. [OWASP Top 10](https://owasp.org/www-project-top-ten/) (en), riesgos de aplicaciones web
5. [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) (en), guías de configuración segura
6. [INCIBE, sección para empresas](https://www.incibe.es/empresas) (es)
