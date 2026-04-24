import logging

from fastapi import FastAPI, HTTPException

from .database import Base, check_database_connection, engine
from .routers import auth, conversaciones, faq, programas, users

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Rivia Backend",
    description="API base para el asistente virtual academico del SENA",
    version="0.1.0",
)


@app.on_event("startup")
def on_startup():
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Tablas verificadas o creadas correctamente")
    except Exception as exc:
        logger.warning("No fue posible inicializar la base de datos: %s", exc)


@app.get("/")
def root():
    return {
        "message": "Backend Rivia operativo",
        "docs": "/docs",
    }


@app.get("/health/db")
def database_health():
    try:
        check_database_connection()
        return {"database": "connected"}
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {exc}") from exc


app.include_router(auth.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(programas.router, prefix="/api")
app.include_router(faq.router, prefix="/api")
app.include_router(conversaciones.router, prefix="/api")
