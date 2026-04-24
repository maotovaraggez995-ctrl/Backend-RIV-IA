from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db


router = APIRouter(prefix="/faq", tags=["FAQ"])


@router.get("", response_model=list[schemas.FAQRead])
def get_faqs(
    categoria_id: int | None = Query(default=None),
    db: Session = Depends(get_db),
):
    return crud.list_faqs(db, categoria_id=categoria_id)


@router.post("", response_model=schemas.FAQRead, status_code=status.HTTP_201_CREATED)
def create_faq(faq_in: schemas.FAQCreate, db: Session = Depends(get_db)):
    return crud.create_faq(db, faq_in)
