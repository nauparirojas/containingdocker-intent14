## Incidencias y limitaciones del entorno Docker

### Problema identificado

Durante la ejecución de la práctica se presentaron inconvenientes al iniciar el motor de Docker Desktop en el equipo local. Al ejecutar el comando:

```powershell
docker compose ps
```

se obtuvo el siguiente error:

```text
failed to connect to the docker API at
npipe:////./pipe/dockerDesktopLinuxEngine

The system cannot find the file specified.
```

El error indica que Docker CLI no pudo establecer comunicación con el motor Linux de Docker Desktop. Se identificó como limitación del entorno local la falta de condiciones de virtualización compatibles para iniciar dicho motor.

### Acciones realizadas

- Se instaló y configuró el entorno de desarrollo de Python y Django.
- Se desarrolló el servicio REST con Django REST Framework.
- Se ejecutaron las migraciones de la aplicación.
- Se verificó el endpoint `GET /api/products/`, obteniendo una respuesta HTTP 200 OK.
- Se registró un producto de prueba mediante POST y se comprobó su consulta mediante GET.
- Se verificó el endpoint `/health/`, que devolvió el estado `healthy` y la conexión a la base de datos local SQLite.

### Estado de las pruebas

| Componente | Estado |
|---|---|
| Proyecto Django 5 | Verificado localmente |
| API REST de productos | Verificada localmente |
| Registro y consulta de productos | Verificados |
| Endpoint Health Check | Verificado con SQLite |
| Dockerfile multi-stage | Configurado, sin ejecución validada |
| Docker Compose | Configurado, sin ejecución validada |
| PostgreSQL 15 en contenedor | Pendiente de validación |
| Comunicación entre contenedores | Pendiente de validación |

### Conclusión

La aplicación y sus endpoints REST fueron desarrollados y comprobados en el entorno local mediante Django y SQLite. Se elaboraron los archivos de configuración para la contenedorización con Docker y la integración con PostgreSQL 15; sin embargo, no fue posible validar su ejecución debido a que Docker Desktop no pudo iniciar su motor Linux en el equipo utilizado.

Por tanto, el despliegue mediante Docker Compose queda pendiente de comprobación en un equipo o entorno compatible con los requisitos de virtualización. No se considera que la ejecución de los contenedores ni la conexión con PostgreSQL 15 hayan sido verificadas.
