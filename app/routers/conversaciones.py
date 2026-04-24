from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..dependencies import get_current_user
from ..models import Usuario


router = APIRouter(prefix="/conversaciones", tags=["Conversaciones"])


@router.get("/me", response_model=list[schemas.ConversacionRead])
def get_my_conversations(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return crud.list_conversaciones_by_user(db, current_user.id_usuario)


@router.post("/me", response_model=schemas.ConversacionRead, status_code=status.HTTP_201_CREATED)
def create_my_conversation(
    chat_in: schemas.ConversacionCreate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return crud.create_conversacion(db, current_user.id_usuario, chat_in)
