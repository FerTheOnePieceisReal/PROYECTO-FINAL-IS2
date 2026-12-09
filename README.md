# Microblog – Aplicación web de microblogging



## 1. Descripción



Microblog es una aplicación web desarrollada con Flask que permite a los usuarios crear y compartir publicaciones, interactuar con otros usuarios y comunicarse mediante mensajes privados.



El proyecto incorpora autenticación, gestión de perfiles, seguimiento de usuarios, búsqueda, traducción, notificaciones y procesamiento de tareas en segundo plano. Además, cuenta con una API REST para gestionar usuarios y autenticación mediante tokens.



El proyecto incluye pruebas automatizadas y un proceso de integración continua con Jenkins y análisis estático mediante SonarQube.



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

│   ├── api/              # API REST y autenticación mediante tokens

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

│   ├── openapi.yaml       # Especificación de la API REST

│   └── CASOS_PRUEBA_REPOSITORIO.md

│

├── migrations/            # Migraciones de base de datos

├── scripts/               # Scripts de automatización

├── tests/

│   ├── api/               # Pruebas de API

│   ├── functional/        # Pruebas funcionales

│   ├── integration/       # Pruebas de integración

│   └── unit/              # Pruebas unitarias

│

├── deployment/            # Archivos de despliegue

├── Jenkinsfile            # Pipeline de integración continua

├── Dockerfile             # Configuración de Docker

├── pyproject.toml         # Configuración y dependencias

├── poetry.lock            # Versiones bloqueadas

└── microblog.py           # Punto de entrada de Flask

```


## 8. Modelo de dominio

El modelo de dominio de Microblog está compuesto por cinco entidades principales: User, Post, Message, Notification y Task.

Estas entidades representan la gestión de usuarios, publicaciones, comunicación privada, notificaciones y procesamiento de tareas en segundo plano.

La relación de seguimiento entre usuarios se implementa mediante una tabla intermedia denominada `followers`.

### Diagrama de clases

![Diagrama de clases del dominio](docs/diagramas/modelo_dominio.png)



## 9. Casos de uso

El diagrama de casos de uso presenta las funcionalidades disponibles para los visitantes y los usuarios autenticados de Microblog.

![Diagrama de casos de uso](docs/diagramas/casos_uso.png)


## 10. Arquitectura del sistema

Microblog utiliza una arquitectura modular basada en Flask Blueprints, con separación de responsabilidades entre presentación, servicios, modelos y persistencia.

La aplicación integra servicios externos para búsqueda, procesamiento de tareas y envío de correos. Además, utiliza herramientas de integración continua para automatizar pruebas, análisis de calidad, rendimiento y seguridad.

La organización toma como referencia principios de separación de responsabilidades de Clean Architecture, aunque no implementa estrictamente todas sus capas.

### Diagrama de arquitectura

![Diagrama de arquitectura de Microblog](docs/diagramas/arquitectura.png)


## 11. Organización de paquetes y módulos

El proyecto está organizado en paquetes que separan las funcionalidades principales de la aplicación. Cada módulo utiliza Flask Blueprints para organizar sus rutas y responsabilidades.

- `main`: página principal, publicaciones, perfiles y funcionalidades sociales.
- `auth`: registro, inicio de sesión y recuperación de contraseñas.
- `api`: servicios REST de usuarios, autenticación y tokens.
- `errors`: gestión de errores.
- `services`: lógica reutilizable para notificaciones y tokens.
- `models.py`: entidades y relaciones de la base de datos.

### Diagrama de paquetes

![Diagrama de paquetes de Microblog](docs/diagramas/paquetes.png)

## 8. API REST



El proyecto proporciona una API REST bajo el prefijo:



```text

/api

```



### Endpoints disponibles



| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/api/users` | Registrar un usuario |
| GET | `/api/users` | Listar usuarios con paginación |
| GET | `/api/users/{id}` | Consultar un usuario |
| PUT | `/api/users/{id}` | Actualizar el perfil propio |
| GET | `/api/users/{id}/followers` | Consultar seguidores |
| GET | `/api/users/{id}/following` | Consultar usuarios seguidos |
| POST | `/api/tokens` | Obtener un token de autenticación |
| DELETE | `/api/tokens` | Revocar el token |



Los endpoints protegidos requieren autenticación mediante tokens.



La API contempla validación de datos, control de acceso, paginación y respuestas de error en formato JSON.



### Documentación OpenAPI



La especificación de la API se encuentra en:



[`docs/openapi.yaml`](docs/openapi.yaml)



Está desarrollada utilizando OpenAPI 3.0.3.



Para validar el archivo de documentación:



```bash

poetry run openapi-spec-validator docs/openapi.yaml

```



## 9. Pruebas automatizadas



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



## 10. Integración continua y análisis de calidad



El proyecto utiliza Jenkins para automatizar el proceso de integración continua.



El pipeline está definido en el archivo `Jenkinsfile` y contiene las siguientes etapas:



1. **Descargar proyecto:** obtiene el código fuente de la rama `development`.

2. **Instalar dependencias:** instala las dependencias del proyecto mediante Poetry.

3. **Ejecutar pruebas:** ejecuta el script de pruebas automatizadas y publica los resultados JUnit.

4. **Análisis SonarQube:** analiza el código fuente y utiliza el reporte de cobertura generado durante las pruebas.



El análisis de calidad se realiza mediante SonarQube y SonarScanner.



El pipeline permite verificar la ejecución de las pruebas y analizar la calidad del código de forma automatizada.



## 11. Despliegue



El repositorio incluye un `Dockerfile` y un script `boot.sh` para preparar la aplicación en un entorno de contenedores.



La configuración de despliegue puede requerir una base de datos y servicios externos según las funcionalidades que se deseen habilitar.



## 12. Repositorio



Código fuente:



[PROYECTO-FINAL-IS2 – GitHub](https://github.com/FerTheOnePieceisReal/PROYECTO-FINAL-IS2)



Rama principal de trabajo:



`development`



---



**Proyecto desarrollado como parte del curso de Ingeniería de Software II.**
