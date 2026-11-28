# Ejemplo: anatomía de un phishing

Un correo inventado, con las señales marcadas. Los dominios usan `.example`, reservados para ejemplos.

```
De:      Banco Cerro Verde Seguridad <alertas@bancocerroverdeverificacion.example>
Para:    contabilidad@guayabo.example
Asunto:  URGENTE: su usuario será bloqueado en 24 horas

Estimado cliente:

Detectamos un acceso inusual en su banca en línea. Para evitar el bloqueo
de su cuenta empresarial, confirme sus datos en las próximas 24 horas:

    [ Verificar mi cuenta ]   (el enlace lleva a http://bancocerroverde.example.login-seguro.example)

Si no confirma, su cuenta será suspendida y deberá presentarse en agencia.

Adjunto: Comprobante_bloqueo.pdf.zip
```

| N.° | Señal | Dónde |
|---:|---|---|
| 1 | Urgencia y amenaza | "URGENTE", "24 horas", "será suspendida" |
| 2 | Remitente con dominio parecido pero distinto al del banco | `bancocerroverdeverificacion.example` |
| 3 | Saludo genérico | "Estimado cliente" en vez del nombre de la empresa |
| 4 | Enlace que no va donde dice | El dominio real es `login-seguro.example`; lo que va antes es un subdominio engañoso |
| 5 | Sin cifrado en el enlace | `http` y no `https` (aunque muchos sitios falsos ya usan `https`, así que no es garantía) |
| 6 | Adjunto con doble extensión y comprimido | `.pdf.zip` |
| 7 | Pide confirmar datos | Ningún banco pide credenciales por correo |

Qué hacer: no hacer clic, no abrir el adjunto, reportarlo a TI con el botón o el correo de reporte, y si hay duda real, llamar al banco al número que está en la tarjeta o en el sitio oficial escrito a mano en el navegador.
