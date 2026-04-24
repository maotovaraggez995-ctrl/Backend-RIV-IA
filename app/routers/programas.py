from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db


router = APIRouter(prefix="/programas", tags=["Programas"])


@router.get("", response_model=list[schemas.ProgramaRead])
def get_programas(db: Session = Depends(get_db)):
    return crud.list_programas(db)


@router.post("", response_model=schemas.ProgramaRead, status_code=status.HTTP_201_CREATED)
def create_programa(programa_in: schemas.ProgramaCreate, db: Session = Depends(get_db)):
    return crud.create_programa(db, programa_in)
