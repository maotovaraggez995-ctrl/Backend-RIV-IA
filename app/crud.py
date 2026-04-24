from sqlalchemy.orm import Session, joinedload

from . import models, schemas
from .security import get_password_hash, verify_password


def get_user_by_email(db: Session, email: str):
    return db.query(models.Usuario).filter(models.Usuario.correo == email).first()


def create_user(db: Session, user_in: schemas.UsuarioCreate):
    user = models.Usuario(
        nombre=user_in.nombre,
        correo=user_in.correo,
        password=get_password_hash(user_in.password),
        id_rol=user_in.id_rol,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, correo: str, password: str):
    user = get_user_by_email(db, correo)
    if not user or not verify_password(password, user.password):
        return None
    return user


def list_programas(db: Session):
    return (
        db.query(models.Programa)
        .options(joinedload(models.Programa.requisitos))
        .order_by(models.Programa.nombre.asc())
        .all()
    )


def create_programa(db: Session, programa_in: schemas.ProgramaCreate):
    programa = models.Programa(**programa_in.model_dump())
    db.add(programa)
    db.commit()
    db.refresh(programa)
    return programa


def list_faqs(db: Session, categoria_id: int | None = None):
    query = db.query(models.FAQ).options(joinedload(models.FAQ.categoria))
    if categoria_id is not None:
        query = query.filter(models.FAQ.id_categoria == categoria_id)
    return query.order_by(models.FAQ.id_faq.asc()).all()


def create_faq(db: Session, faq_in: schemas.FAQCreate):
    faq = models.FAQ(**faq_in.model_dump())
    db.add(faq)
    db.commit()
    db.refresh(faq)
    return faq


def list_conversaciones_by_user(db: Session, user_id: int):
    return (
        db.query(models.Conversacion)
        .filter(models.Conversacion.id_usuario == user_id)
        .order_by(models.Conversacion.fecha.desc())
        .all()
    )


def create_conversacion(db: Session, user_id: int, chat_in: schemas.ConversacionCreate):
    conversacion = models.Conversacion(id_usuario=user_id, **chat_in.model_dump())
    db.add(conversacion)
    db.commit()
    db.refresh(conversacion)
    return conversacion
