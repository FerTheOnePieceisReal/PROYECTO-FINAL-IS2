# Microblog – Aplicación web de microblogging

## Equipo de desarrollo

**Integrantes:**
- Fernanda Raquel Cruz Ponce
- Luciana Milagros Farfan Begazo
- Ronald Joaquin Flores Matheos

## 1. Descripción

Microblog es una aplicación web desarrollada con Flask que permite a los usuarios crear y compartir publicaciones, interactuar con otros usuarios y comunicarse mediante mensajes privados.

El proyecto incorpora autenticación, gestión de perfiles, seguimiento de usuarios, búsqueda, traducción, notificaciones y procesamiento de tareas en segundo plano. Además, cuenta con una API REST para gestionar usuarios y autenticación mediante tokens.

El proyecto incluye pruebas automatizadas y un proceso de integración continua con Jenkins, análisis estático mediante SonarQube, pruebas de rendimiento con Apache JMeter y análisis de seguridad con OWASP ZAP.

## 2. Funcionalidades principales

### Gestión de usuarios
- Registro e inicio de sesión.
- Cierre de sesión.
- Edición del perfil.
- Recuperación y restablecimiento de contraseña.
- Seguimiento y eliminación del seguimiento de otros usuarios.

### Publicaciones
- Creación y visualización de publicaciones.
- Exploración de publicaciones.
- Visualización de perfiles y publicaciones de otros usuarios.
- Búsqueda de publicaciones.
- Traducción de contenido.
- Exportación de publicaciones en formato JSON.

### Comunicación y notificaciones
- Envío y recepción de mensajes privados.
- Consulta de mensajes.
- Notificaciones para los usuarios.
- Seguimiento del progreso de tareas en segundo plano.

## 3. Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.13 | Lenguaje de programación |
| Flask 3 | Framework web |
| Flask-SQLAlchemy | Gestión de base de datos |
| SQLAlchemy | ORM |
| Flask-Migrate / Alembic | Migraciones de base de datos |
| Flask-Login | Gestión de sesiones |
| Flask-WTF | Formularios |
| Flask-Mail | Envío de correos |
| Elasticsearch | Búsqueda de contenido |
| Redis | Almacenamiento y conexión para tareas |
| RQ | Procesamiento de tareas en segundo plano |
| Selenium | Pruebas funcionales |
| Pytest | Pruebas automatizadas |
| Jenkins | Integración continua |
| SonarQube | Análisis estático y calidad del código |
| Apache JMeter | Pruebas de rendimiento |
| OWASP ZAP | Análisis de seguridad |
| Docker | Contenedorización y despliegue |
| OpenAPI 3.0.3 | Documentación de la API REST |
| Poetry | Gestión de dependencias |

## 4. Requisitos previos

Para instalar y ejecutar el proyecto se necesita:

- Python 3.13 o superior.
- Git.
- Poetry 2.x.

La aplicación utiliza SQLite por defecto, por lo que no es necesario instalar PostgreSQL para una ejecución básica.

Algunas funcionalidades adicionales requieren servicios externos:

- Elasticsearch para la búsqueda avanzada.
- Redis para ejecutar tareas en segundo plano.
- Un servidor SMTP para el envío de correos.
- Una clave de Microsoft Translator para utilizar el servicio de traducción.

## 5. Instalación y configuración

### 5.1. Clonar el repositorio

```bash
git clone https://github.com/FerTheOnePieceisReal/PROYECTO-FINAL-IS2.git
cd PROYECTO-FINAL-IS2
```

### 5.2. Instalar las dependencias

```bash
poetry install --with dev
```

Este comando instala las dependencias principales y las herramientas de desarrollo y pruebas.

### 5.3. Configurar las variables de entorno

La aplicación permite configurar sus parámetros mediante un archivo `.env` en la raíz del proyecto.

Ejemplo de configuración:

```env
SECRET_KEY=una-clave-segura
DATABASE_URL=sqlite:///app.db

ELASTICSEARCH_URL=
REDIS_URL=redis://localhost:6379/0

MAIL_SERVER=
MAIL_PORT=587
MAIL_USE_TLS=1
MAIL_USERNAME=
MAIL_PASSWORD=

MS_TRANSLATOR_KEY=
```

Las variables de servicios externos deben completarse cuando se deseen utilizar esas funcionalidades.

**Importante:** no se deben subir credenciales, contraseñas ni claves privadas al repositorio.

Si no se configura `DATABASE_URL`, la aplicación utiliza SQLite con una base de datos local.

## 6. Ejecución de la aplicación

Aplicar las migraciones de la base de datos:

```bash
poetry run flask db upgrade
```

Iniciar el servidor de desarrollo:

```bash
poetry run flask run
```

La aplicación estará disponible en:

http://127.0.0.1:5000

## 7. Estructura del proyecto

```text
PROYECTO-FINAL-IS2/
│
├── app/
│   ├── api/               # API REST y autenticación mediante tokens
│   ├── auth/              # Registro, inicio de sesión y autenticación
│   ├── errors/            # Manejo de errores
│   ├── main/              # Funcionalidades principales
│   ├── services/          # Servicios de aplicación
│   ├── static/            # Archivos estáticos
│   ├── templates/         # Plantillas HTML
│   ├── translations/      # Traducciones
│   ├── models.py          # Modelos de datos
│   ├── search.py          # Integración con Elasticsearch
│   ├── tasks.py           # Tareas en segundo plano
│   └── __init__.py        # Inicialización de Flask
│
├── docs/
│   ├── diagramas/
│   │   ├── modelo_dominio.png
│   │   ├── casos_uso.png
│   │   ├── arquitectura.png
│   │   └── paquetes.png
│   ├── openapi.yaml       # Especificación de la API REST
│   └── CASOS_PRUEBA_REPOSITORIO.md
│
├── migrations/            # Migraciones de base de datos
├── scripts/               # Scripts de automatización
├── tests/
│   ├── api/                # Pruebas de API
│   ├── functional/         # Pruebas funcionales
│   ├── integration/        # Pruebas de integración
│   └── unit/               # Pruebas unitarias
│
├── deployment/             # Archivos de despliegue
├── reports/                # Reportes de pruebas y análisis
├── Jenkinsfile             # Pipeline de integración continua
├── Dockerfile              # Configuración de Docker
├── pyproject.toml          # Configuración y dependencias
├── poetry.lock             # Versiones bloqueadas
└── microblog.py            # Punto de entrada de Flask
```

## 8. Modelo de dominio

El modelo de dominio de Microblog está compuesto por cinco entidades principales: `User`, `Post`, `Message`, `Notification` y `Task`.

Estas entidades representan la gestión de usuarios, publicaciones, comunicación privada, notificaciones y procesamiento de tareas en segundo plano.

La relación de seguimiento entre usuarios se implementa mediante una tabla intermedia denominada `followers`, que permite establecer una relación de muchos a muchos entre usuarios.

### Diagrama de clases del dominio

![Diagrama de clases del dominio](docs/diagramas/modelo_dominio.png)

## 9. Casos de uso

El diagrama de casos de uso presenta las funcionalidades disponibles para los visitantes y los usuarios autenticados de Microblog.

Entre las principales interacciones se encuentran el registro, inicio de sesión, publicación de contenido, búsqueda, seguimiento de usuarios, mensajería privada y consulta de notificaciones.

### Diagrama de casos de uso

![Diagrama de casos de uso](docs/diagramas/casos_uso.png)

## 10. Arquitectura del sistema

Microblog utiliza una arquitectura modular basada en Flask Blueprints, con separación de responsabilidades entre presentación, servicios, modelos y persistencia.

La aplicación integra servicios externos para búsqueda, procesamiento de tareas y envío de correos. Además, utiliza herramientas de integración continua para automatizar pruebas, análisis de calidad, rendimiento y seguridad.

La organización toma como referencia principios de separación de responsabilidades de Clean Architecture. Sin embargo, no implementa estrictamente todas sus capas ni una arquitectura DDD completa.

### Diagrama de arquitectura

![Diagrama de arquitectura de Microblog](docs/diagramas/arquitectura.png)

## 11. Organización de paquetes y módulos

El proyecto está organizado en paquetes que separan las funcionalidades principales de la aplicación. Los módulos utilizan Flask Blueprints para organizar sus rutas y responsabilidades.

| Paquete o módulo | Responsabilidad |
|---|---|
| `main` | Página principal, publicaciones, perfiles y funcionalidades sociales. |
| `auth` | Registro, inicio de sesión y recuperación de contraseñas. |
| `api` | Servicios REST para usuarios y autenticación mediante tokens. |
| `errors` | Gestión y tratamiento de errores de la aplicación. |
| `services` | Servicios reutilizables para notificaciones y gestión de tokens. |
| `models.py` | Definición de entidades y relaciones de la base de datos. |
| `search.py` | Integración con Elasticsearch para la búsqueda de contenido. |
| `tasks.py` | Definición de tareas que se ejecutan en segundo plano. |

### Diagrama de paquetes

![Diagrama de paquetes de Microblog](docs/diagramas/paquetes.png)

## 12. API REST

La API REST de Microblog utiliza el prefijo `/api` y está documentada mediante OpenAPI 3.0.3.

### 12.1. Operaciones disponibles

| Método | Endpoint | Parámetros | Cuerpo de la solicitud | Descripción |
|---|---|---|---|---|
| POST | `/api/users` | Ninguno | `username`, `email`, `password`, `about_me` (opcional) | Registrar usuario |
| GET | `/api/users` | `page`, `per_page` | Ninguno | Listar usuarios paginados |
| GET | `/api/users/{id}` | `id` (ruta) | Ninguno | Consultar usuario |
| PUT | `/api/users/{id}` | `id` (ruta) | `username`, `email`, `about_me` (opcionales) | Actualizar perfil propio |
| GET | `/api/users/{id}/followers` | `id`, `page`, `per_page` | Ninguno | Consultar seguidores |
| GET | `/api/users/{id}/following` | `id`, `page`, `per_page` | Ninguno | Consultar usuarios seguidos |
| POST | `/api/tokens` | Ninguno | Credenciales mediante Basic Auth | Obtener token |
| DELETE | `/api/tokens` | Ninguno | Ninguno | Revocar token |

### 12.2. Autenticación

La API utiliza dos mecanismos de autenticación:

- **Basic Auth:** se utiliza para solicitar un token de autenticación.
- **Bearer Token:** se utiliza para acceder a las operaciones protegidas.

Las operaciones protegidas requieren un token válido y pueden devolver errores HTTP cuando falta la autenticación o no se cuenta con los permisos necesarios.

### 12.3. Modelos y entidades

La especificación OpenAPI define los siguientes esquemas:

- `NewUser`: información necesaria para registrar un usuario, incluyendo nombre de usuario, correo, contraseña y descripción opcional.
- `UpdateUser`: información que puede modificarse en el perfil.
- `User`: información del usuario, fecha de última conexión, descripción y estadísticas de publicaciones y seguidores.
- `PaginatedUsers`: colección de usuarios con metadatos de paginación y enlaces.
- `Error`: información del error y su descripción.

Los parámetros `page` y `per_page` permiten controlar la paginación. Sus valores predeterminados son 1 y 10, respectivamente, con un máximo de 100 elementos por página.

### 12.4. Documentación OpenAPI

La especificación completa se encuentra en [`docs/openapi.yaml`](docs/openapi.yaml).

## 13. Pruebas automatizadas

El proyecto cuenta con diferentes niveles de pruebas:

| Tipo de prueba | Ubicación |
|---|---|
| Unitarias | `tests/unit/` |
| Integración | `tests/integration/` |
| Funcionales | `tests/functional/` |
| API | `tests/api/` |

Para ejecutar las pruebas de API:

```bash
poetry run pytest tests/api/test_users_api.py -v
```

Para ejecutar la suite de integración continua en Windows PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File scripts/run_ci_tests.ps1
```

Este script prepara el entorno de pruebas, inicia la aplicación cuando corresponde, ejecuta las pruebas automatizadas, genera los reportes y finaliza el servidor.

La suite completa ha obtenido el siguiente resultado en la última ejecución local y en Jenkins:

**115 pruebas aprobadas.**

También se genera un reporte de cobertura en `coverage.xml` y un reporte de resultados de pruebas en `reports/resultados.xml`.

## 14. Integración continua y análisis de calidad

El proyecto utiliza Jenkins para automatizar el proceso de integración y validación del código.

El pipeline está definido en el archivo `Jenkinsfile` y contiene ocho etapas:

1. **Descargar proyecto:** obtiene el código fuente de la rama `development` desde GitHub.
2. **Instalar dependencias:** instala las dependencias y herramientas de desarrollo mediante Poetry.
3. **Ejecutar pruebas:** ejecuta el script de pruebas automatizadas y publica los resultados en formato JUnit.
4. **Análisis SonarQube:** analiza el código fuente y utiliza el reporte de cobertura generado durante las pruebas.
5. **Construir imagen Docker:** construye la imagen de la aplicación para su ejecución en contenedores.
6. **Desplegar con Docker:** crea el contenedor de la aplicación, configura su volumen persistente y verifica que el servicio responda correctamente.
7. **Pruebas de rendimiento con Apache JMeter:** ejecuta un plan de pruebas automatizado y valida los resultados de las solicitudes.
8. **Análisis de seguridad con OWASP ZAP:** realiza un análisis automatizado de seguridad y genera un reporte con los hallazgos encontrados.

### Herramientas y reportes

| Herramienta | Finalidad | Resultado |
|---|---|---|
| Jenkins | Orquestación del pipeline | Consola y estado de ejecución |
| Pytest | Pruebas automatizadas | Resultados JUnit |
| SonarQube | Análisis estático y calidad | Informe de análisis |
| Docker | Construcción y despliegue | Imagen y contenedor |
| Apache JMeter | Pruebas de rendimiento | Archivos `.jtl` y logs |
| OWASP ZAP | Análisis de seguridad | Reporte HTML |

Los reportes generados permiten revisar los resultados de las pruebas, la cobertura, el rendimiento y los hallazgos de seguridad.

## 15. Despliegue

El repositorio incluye un `Dockerfile` para construir una imagen de la aplicación y ejecutar Microblog dentro de un contenedor.

El pipeline de Jenkins construye la imagen `microblog-is2:jenkins` y despliega el contenedor `microblog-is2-jenkins`.

La aplicación desplegada mediante este proceso utiliza el puerto 5002 del equipo anfitrión, que se comunica con el puerto 5000 del contenedor.

También se configura un volumen Docker para conservar los datos de SQLite utilizados por el despliegue.

La disponibilidad de la aplicación se verifica mediante una solicitud HTTP después de iniciar el contenedor.

## 16. Repositorio

**Código fuente:**

[PROYECTO-FINAL-IS2 – GitHub](https://github.com/FerTheOnePieceisReal/PROYECTO-FINAL-IS2)

**Rama principal de trabajo:**

`development`

---

**Proyecto desarrollado como parte del curso de Ingeniería de Software II.**