from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import relationship

from .database import Base


class Rol(Base):
    __tablename__ = "roles"

    id_rol = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True, nullable=False)

    usuarios = relationship("Usuario", back_populates="rol")


class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    correo = Column(String(100), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    id_rol = Column(Integer, ForeignKey("roles.id_rol"), nullable=False)
    fecha_registro = Column(DateTime, server_default=func.now(), nullable=False)

    rol = relationship("Rol", back_populates="usuarios")
    postulaciones = relationship("Postulacion", back_populates="usuario")
    practicas = relationship("Practica", back_populates="usuario")
    certificaciones = relationship("Certificacion", back_populates="usuario")
    conversaciones = relationship("Conversacion", back_populates="usuario")


class Programa(Base):
    __tablename__ = "programas"

    id_programa = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(150), nullable=False, index=True)
    descripcion = Column(Text)
    duracion = Column(Integer)
    modalidad = Column(String(50))

    requisitos = relationship("RequisitoPrograma", back_populates="programa")
    fichas = relationship("Ficha", back_populates="programa")
    postulaciones = relationship("Postulacion", back_populates="programa")
    certificaciones = relationship("Certificacion", back_populates="programa")


class RequisitoPrograma(Base):
    __tablename__ = "requisitos_programa"

    id_requisito = Column(Integer, primary_key=True, index=True)
    id_programa = Column(Integer, ForeignKey("programas.id_programa"), nullable=False)
    descripcion = Column(Text, nullable=False)

    programa = relationship("Programa", back_populates="requisitos")


class Ficha(Base):
    __tablename__ = "fichas"

    id_ficha = Column(Integer, primary_key=True, index=True)
    id_programa = Column(Integer, ForeignKey("programas.id_programa"), nullable=False)
    numero_ficha = Column(String(50), nullable=False, unique=True)
    jornada = Column(String(50), nullable=False)

    programa = relationship("Programa", back_populates="fichas")
    instructores = relationship("FichaInstructor", back_populates="ficha")


class Instructor(Base):
    __tablename__ = "instructores"

    id_instructor = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    especialidad = Column(String(100))

    fichas = relationship("FichaInstructor", back_populates="instructor")


class FichaInstructor(Base):
    __tablename__ = "ficha_instructor"

    id = Column(Integer, primary_key=True, index=True)
    id_ficha = Column(Integer, ForeignKey("fichas.id_ficha"), nullable=False)
    id_instructor = Column(Integer, ForeignKey("instructores.id_instructor"), nullable=False)

    ficha = relationship("Ficha", back_populates="instructores")
    instructor = relationship("Instructor", back_populates="fichas")


class Postulacion(Base):
    __tablename__ = "postulaciones"

    id_postulacion = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_programa = Column(Integer, ForeignKey("programas.id_programa"), nullable=False)
    fecha = Column(Date, server_default=func.current_date(), nullable=False)
    estado = Column(String(50), nullable=False)

    usuario = relationship("Usuario", back_populates="postulaciones")
    programa = relationship("Programa", back_populates="postulaciones")


class Practica(Base):
    __tablename__ = "practicas"

    id_practica = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    empresa = Column(String(150), nullable=False)
    estado = Column(String(50), nullable=False)
    fecha_inicio = Column(Date)
    fecha_fin = Column(Date)

    usuario = relationship("Usuario", back_populates="practicas")


class Certificacion(Base):
    __tablename__ = "certificaciones"

    id_certificacion = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    id_programa = Column(Integer, ForeignKey("programas.id_programa"), nullable=False)
    fecha = Column(Date, nullable=False)

    usuario = relationship("Usuario", back_populates="certificaciones")
    programa = relationship("Programa", back_populates="certificaciones")


class Categoria(Base):
    __tablename__ = "categorias"

    id_categoria = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False, unique=True)

    faqs = relationship("FAQ", back_populates="categoria")


class FAQ(Base):
    __tablename__ = "faq"

    id_faq = Column(Integer, primary_key=True, index=True)
    pregunta = Column(Text, nullable=False)
    respuesta = Column(Text, nullable=False)
    id_categoria = Column(Integer, ForeignKey("categorias.id_categoria"), nullable=False)

    categoria = relationship("Categoria", back_populates="faqs")


class Documento(Base):
    __tablename__ = "documentos"

    id_documento = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(200), nullable=False)
    contenido = Column(Text, nullable=False)
    fuente = Column(String(200))


class Conversacion(Base):
    __tablename__ = "conversaciones"

    id_conversacion = Column(Integer, primary_key=True, index=True)
    id_usuario = Column(Integer, ForeignKey("usuarios.id_usuario"), nullable=False)
    mensaje = Column(Text, nullable=False)
    respuesta = Column(Text)
    fecha = Column(DateTime, server_default=func.now(), nullable=False)

    usuario = relationship("Usuario", back_populates="conversaciones")
