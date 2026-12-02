# Product Service — Contenedorización con Docker y Docker Compose (Semana 14)

Servicio RESTful desarrollado con **Django 5** y **Django REST Framework**, contenedorizado mediante **Docker** (multi-stage build, usuario no-root) y orquestado con **Docker Compose** junto a **PostgreSQL 15**.

## Diagrama de Arquitectura

```text
+---------------------------------------------------------------+
| Host (Puerto 8000 expuesto)                                   |
|                                                               |
|   [ Cliente / Postman / Navegador ]                           |
|                 |  HTTP :8000                                 |
|                 v                                             |
|   +-------------------------------------------------------+   |
|   | Red Interna Docker: internal_net (bridge)             |   |
|   |                                                       |   |
|   |   +-----------------------+      +----------------+   |   |
|   |   | Servicio: web         |      | Servicio: db   |   |   |
|   |   | Django + DRF          | TCP  | PostgreSQL 15  |   |   |
|   |   | Gunicorn (:8000)      |----->| (:5432 interno)|   |   |
|   |   | Usuario: appuser      |      | Sin puerto host|   |   |
|   |   | Health: /health/      |      +-------+--------+   |   |
|   |   +-----------------------+              |            |   |
|   +------------------------------------------|------------+   |
|                                              v                |
|                                  [ Volumen: pgdata_product ]  |
+---------------------------------------------------------------+
