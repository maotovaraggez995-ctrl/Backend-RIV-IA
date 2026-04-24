from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None


class RolBase(BaseModel):
    nombre: str = Field(..., max_length=50)


class RolRead(RolBase):
    id_rol: int

    model_config = ConfigDict(from_attributes=True)


class UsuarioBase(BaseModel):
    nombre: str = Field(..., max_length=100)
    correo: EmailStr
    id_rol: int


class UsuarioCreate(UsuarioBase):
    password: str = Field(..., min_length=6, max_length=255)


class UsuarioLogin(BaseModel):
    correo: EmailStr
    password: str


class UsuarioRead(UsuarioBase):
    id_usuario: int
    fecha_registro: datetime
    rol: Optional[RolRead] = None

    model_config = ConfigDict(from_attributes=True)


class RequisitoRead(BaseModel):
    id_requisito: int
    descripcion: str

    model_config = ConfigDict(from_attributes=True)


class ProgramaBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    duracion: Optional[int] = None
    modalidad: Optional[str] = None


class ProgramaCreate(ProgramaBase):
    pass


class ProgramaRead(ProgramaBase):
    id_programa: int
    requisitos: list[RequisitoRead] = []

    model_config = ConfigDict(from_attributes=True)


class CategoriaBase(BaseModel):
    nombre: str


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaRead(CategoriaBase):
    id_categoria: int

    model_config = ConfigDict(from_attributes=True)


class FAQBase(BaseModel):
    pregunta: str
    respuesta: str
    id_categoria: int


class FAQCreate(FAQBase):
    pass


class FAQRead(FAQBase):
    id_faq: int
    categoria: Optional[CategoriaRead] = None

    model_config = ConfigDict(from_attributes=True)


class ConversacionBase(BaseModel):
    mensaje: str
    respuesta: Optional[str] = None


class ConversacionCreate(ConversacionBase):
    pass


class ConversacionRead(ConversacionBase):
    id_conversacion: int
    id_usuario: int
    fecha: datetime

    model_config = ConfigDict(from_attributes=True)


class DocumentoBase(BaseModel):
    titulo: str
    contenido: str
    fuente: Optional[str] = None


class DocumentoCreate(DocumentoBase):
    pass


class DocumentoRead(DocumentoBase):
    id_documento: int

    model_config = ConfigDict(from_attributes=True)


class PostulacionBase(BaseModel):
    id_programa: int
    estado: str


class PostulacionCreate(PostulacionBase):
    pass


class PostulacionRead(PostulacionBase):
    id_postulacion: int
    id_usuario: int
    fecha: date

    model_config = ConfigDict(from_attributes=True)
