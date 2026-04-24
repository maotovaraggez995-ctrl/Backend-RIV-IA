from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db
from ..security import create_access_token


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=schemas.UsuarioRead, status_code=status.HTTP_201_CREATED)
def register(user_in: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    existing_user = crud.get_user_by_email(db, user_in.correo)
    if existing_user:
        raise HTTPException(status_code=400, detail="El correo ya se encuentra registrado")
    return crud.create_user(db, user_in)


@router.post("/login", response_model=schemas.Token)
def login(credentials: schemas.UsuarioLogin, db: Session = Depends(get_db)):
    user = crud.authenticate_user(db, credentials.correo, credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contrasena incorrectos",
        )

    access_token = create_access_token(str(user.id_usuario))
    return schemas.Token(access_token=access_token)
