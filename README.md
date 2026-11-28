# Ciberseguridad e ISO/IEC 27002

Curso de ciberseguridad para estudiantes de Informática Administrativa de la UNAH, armado por estudiantes. Cubre los principios de la seguridad de la información, las amenazas más comunes, la gestión de riesgos, los controles (con la organización de la norma ISO/IEC 27002 explicada con nuestras palabras y relacionada con los CIS Controls y el NIST Cybersecurity Framework), contraseñas y doble factor, respaldos y respuesta a incidentes. Cada tema trae teoría con casos resueltos y ejercicios de casos del tipo "pasó esto en la empresa: ¿qué control falló y qué harías?", con las soluciones aparte.

Los ejemplos usan Comercial El Guayabo, la empresa hondureña inventada que comparten todos los repos de la organización.

Este repo es de una comunidad estudiantil. No es material oficial de la UNAH ni de ninguna clase.

## Sobre la ISO/IEC 27002 y los derechos de autor

Las normas ISO tienen derechos de autor y se compran a ISO o a los organismos nacionales de normalización. Aquí no reproducimos su texto ni la lista de sus controles. Lo que hacemos es explicar con nuestras palabras cómo está organizada la edición de 2022 (cuatro grupos de controles y sus atributos), qué busca cada grupo, y mostrar casos concretos y su relación con dos marcos públicos y gratuitos: los [CIS Controls](https://www.cisecurity.org/controls/v8-1) y el [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework). Si necesitás el texto de la norma, consultá si tu biblioteca o tu empresa tiene acceso. Por favor, no subás a este repo ni a ningún otro el texto de una norma ni presentaciones de clase.

## Información del curso

| | |
|---|---|
| Carrera | Informática Administrativa, UNAH |
| Nivel | Para las clases de seguridad y de la norma ISO 27002, o para tu primer trabajo en TI |
| Lo que necesitás | Leer y pensar casos. Algunos ejemplos usan Python 3.10 o más nuevo y la base del [curso de SQL](https://github.com/informatica-administrativa-unah/sql-de-cero-a-avanzado) |
| Relacionado | El repo [`auditoria-informatica`](https://github.com/informatica-administrativa-unah/auditoria-informatica) usa estos mismos controles para auditar, y [`redes`](https://github.com/informatica-administrativa-unah/redes) explica la segmentación con VLANs |

## Contenido

| Tema | De qué trata |
|---|---|
| [01 Principios de seguridad](01_Principios_de_seguridad/teoria.md) | Confidencialidad, integridad, disponibilidad, otros principios, mínimo privilegio, defensa en profundidad |
| [02 Amenazas comunes](02_Amenazas_comunes/teoria.md) | Phishing y fraude de pagos, malware y ransomware, ataques a contraseñas, vulnerabilidades, errores de configuración, amenazas internas |
| [03 Gestión de riesgos](03_Gestion_de_riesgos/teoria.md) | El proceso completo, valoración de activos, registro de riesgos resuelto, tratamiento, análisis en lempiras |
| [04 Controles: ISO/IEC 27002, CIS y NIST](04_Controles_e_ISO_27002/teoria.md) | Los cuatro grupos de la 27002 con casos, los 18 CIS Controls, las seis funciones del NIST CSF, del riesgo al plan de controles |
| [05 Contraseñas y doble factor](05_Contrasenas_y_MFA/teoria.md) | Lo que pide hoy la NIST SP 800 63B, frases, gestores, tipos de segundo factor, política modelo |
| [06 Respaldos](06_Respaldos/teoria.md) | RPO y RTO, tipos, regla 3 2 1, pruebas de restauración, diseño para la empresa |
| [07 Respuesta a incidentes](07_Respuesta_a_incidentes/teoria.md) | Preparación, detección, contención, erradicación, recuperación, lecciones aprendidas, dos casos completos |

Cada carpeta tiene lo mismo:

```
04_Controles_e_ISO_27002/
├── teoria.md          el capítulo: explicación, casos resueltos, errores comunes y preguntas de repaso
├── ejemplo_*          un documento o script de ejemplo
├── ejercicios.md      10 casos y ejercicios de dificultad creciente
└── soluciones.md      respuestas modelo
```

## Cómo estudiar con esto

1. Leé los temas en orden: los principios y las amenazas dan el vocabulario, el riesgo explica por qué se eligen los controles, y los últimos tres temas son los controles que más importan en la práctica.
2. En cada caso de los ejercicios, contestá siempre las mismas tres preguntas: qué principio se afectó, qué control falló y qué harías (ahora y para que no se repita).
3. Compará con las soluciones. En seguridad casi siempre hay más de una buena respuesta; fijate en el razonamiento.
4. Para practicar en serio: armá el registro de riesgos de una organización que conozcás (sin datos reales sensibles) con la plantilla del tema 03.

## Cómo contribuir

Un caso nuevo, un ejercicio, una corrección o un tema que falta (seguridad en la nube, protección de datos personales, desarrollo seguro). Dale:

1. Hacé fork del repo y creá una rama: `git checkout -b tema-02-caso-nuevo`
2. Escribí con tus palabras y citá fuentes públicas (NIST, CIS, CISA, INCIBE, OWASP). No copiés texto de normas con derechos de autor ni material de clases.
3. Los casos tienen que ser inventados. No subás incidentes reales de empresas con detalles que las identifiquen.
4. Abrí un pull request contando qué cambiaste y por qué.

Para dudas sobre el material, usá Discussions de la organización. Para errores, abrí un issue.

## Licencia

[MIT](LICENSE). Podés usar, copiar y adaptar el material, también en tus clases o tutorías, siempre que dejés el aviso de la licencia. La licencia cubre nuestro texto; las normas y marcos citados tienen sus propias condiciones.
