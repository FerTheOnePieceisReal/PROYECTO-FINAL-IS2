# Análisis de seguridad - OWASP ZAP

## 1. Objetivo

Se realizó un análisis automatizado de seguridad con OWASP ZAP 2.17.0 sobre la API local del proyecto:

- URL analizada: `http://127.0.0.1:5000`
- Fecha del reporte: 8 de diciembre de 2026
- Herramienta: OWASP ZAP 2.17.0
- Evidencia: `reports/security/zap_report_2026-12-08.html`

## 2. Resultados

El reporte identificó los siguientes hallazgos:

| Nivel | Hallazgo | Instancias |
|---|---|---:|
| Medio | Método de autenticación débil | 1 |
| Bajo | El servidor filtra información de versión mediante el encabezado `Server` | Sistémico |
| Bajo | Falta el encabezado `X-Content-Type-Options` | 2 |
| Bajo | No está configurado `Strict-Transport-Security` | 1 |
| Informativo | Petición de autenticación identificada | 1 |

## 3. Descripción y recomendaciones

### Riesgo medio: método de autenticación débil

ZAP identificó el uso de autenticación Basic sobre una conexión HTTP sin cifrado. Las credenciales podrían ser interceptadas por alguien con acceso a la red.

**Recomendación:** utilizar HTTPS con TLS en los entornos desplegados y evitar transmitir credenciales mediante conexiones sin cifrar.

### Riesgo bajo: información de versión del servidor

El encabezado HTTP `Server` expone información sobre el servidor utilizado, lo que podría facilitar la identificación de tecnologías y vulnerabilidades conocidas.

**Recomendación:** reducir u ocultar la información de versión expuesta en los encabezados HTTP.

### Riesgo bajo: falta de X-Content-Type-Options

Se identificó la ausencia del encabezado `X-Content-Type-Options` en dos instancias.

**Recomendación:** configurar el encabezado de respuesta:

`X-Content-Type-Options: nosniff`

Esto ayuda a evitar la interpretación de contenido mediante MIME-sniffing.

### Riesgo bajo: falta de Strict-Transport-Security

No se encontró el encabezado HTTP Strict Transport Security (HSTS).

**Recomendación:** habilitar HSTS cuando la aplicación esté desplegada bajo HTTPS, para indicar a los navegadores que deben utilizar conexiones seguras.

### Hallazgo informativo: petición de autenticación identificada

ZAP reconoció una petición relacionada con el proceso de autenticación. Este resultado es informativo y no representa por sí mismo una vulnerabilidad.

## 4. Conclusión

El análisis permitió identificar un hallazgo de riesgo medio y tres hallazgos de riesgo bajo, además de una alerta informativa.

Los resultados muestran oportunidades de mejora relacionadas principalmente con el cifrado de las comunicaciones, la configuración de encabezados HTTP y la exposición de información del servidor.

El análisis se realizó sobre el entorno local de desarrollo. Por ello, los resultados no representan una certificación de seguridad ni sustituyen una evaluación completa del entorno de producción.

## 5. Evidencia

El reporte HTML generado por OWASP ZAP se encuentra en:

`reports/security/zap_report_2026-12-08.html`