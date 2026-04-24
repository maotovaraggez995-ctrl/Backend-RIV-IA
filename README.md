# Rivia Backend

Backend base para un asistente virtual academico del SENA usando FastAPI y PostgreSQL.

## Version de Python recomendada

Usa Python `3.11` o `3.12`.

Python `3.14.0` puede fallar al instalar dependencias como `pydantic-core` en Windows porque algunas librerias todavia no publican ruedas compatibles y `pip` intenta compilar con Rust.

## Tecnologias

- FastAPI
- SQLAlchemy
- PostgreSQL
- JWT para autenticacion

## Estructura

- `app/main.py`: punto de entrada de la API
- `app/database.py`: configuracion de base de datos
- `app/models.py`: modelos ORM
- `app/schemas.py`: validacion y serializacion
- `app/crud.py`: operaciones principales
- `app/routers/`: rutas organizadas por modulo

## Configuracion

1. Crear y activar un entorno virtual.
2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Copiar variables de entorno:

```bash
copy .env.example .env
```

4. Ajustar las credenciales de base de datos y `SECRET_KEY`.

Variables recomendadas:

```env
DB_USER=postgres
DB_PASS=12345
DB_HOST=localhost
DB_PORT=5432
DB_NAME=rivia_db
```

Ejemplo de `DATABASE_URL`:

```env
DATABASE_URL=postgresql+psycopg2://postgres:tu_password@localhost:5432/rivia_db
```

Tambien puedes usar `DATABASE_URL` directamente si prefieres una sola variable. Si existe, tendra prioridad sobre `DB_USER`, `DB_PASS`, `DB_HOST`, `DB_PORT` y `DB_NAME`.

El proyecto usa el driver `psycopg` v3, por lo que el esquema recomendado es:

```env
DATABASE_URL=postgresql+psycopg://postgres:tu_password@localhost:5432/rivia_bd
```

## Preparar PostgreSQL

Si aun no has creado la base de datos, puedes hacerlo desde `psql`:

```sql
CREATE DATABASE rivia_db;
```

Si tu usuario local no es `postgres` o tu puerto no es `5432`, ajusta esos valores en `.env`.

Ejemplos comunes:

```env
DATABASE_URL=postgresql+psycopg2://postgres:123456@localhost:5432/rivia_db
DATABASE_URL=postgresql+psycopg2://mi_usuario:mi_clave@localhost:5433/rivia_db
```

## Ejecutar

```bash
uvicorn app.main:app --reload
```

## Probar la conexion a PostgreSQL

Cuando el backend este levantado, abre:

```text
http://127.0.0.1:8000/health/db
```

Si la conexion funciona, la API respondera:

```json
{"database":"connected"}
```

Si falla, FastAPI respondera con estado `503` y te mostrara el error para revisar usuario, clave, puerto o nombre de base de datos.

## Endpoints iniciales

- `POST /api/auth/register`
- `POST /api/auth/login`
- `GET /api/users/me`
- `GET /api/programas`
- `POST /api/programas`
- `GET /api/faq`
- `POST /api/faq`
- `GET /api/conversaciones/me`
- `POST /api/conversaciones/me`

## Nota

Esta base esta lista para que luego conectes n8n, ingestion documental y flujo RAG.
