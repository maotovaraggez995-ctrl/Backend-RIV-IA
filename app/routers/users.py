from fastapi import APIRouter, Depends

from ..dependencies import get_current_user
from ..schemas import UsuarioRead


router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UsuarioRead)
def read_current_user(current_user=Depends(get_current_user)):
    return current_user
