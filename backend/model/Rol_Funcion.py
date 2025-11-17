from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Rol_Funcion(Base):
    __tablename__ = "Rol_Funcion"
    __table_args__ = {"schema": "public"}

    id_rol = Column(
        Integer, ForeignKey("public.RolDB.id_rol"), primary_key=True, nullable=False
    )
    id_funcion = Column(
        Integer,
        ForeignKey("public.Funcion.id_funcion"),
        primary_key=True,
        nullable=False,
    )
    active = Column(Boolean)

    # Relaciones
    rol_db = relationship("RolDB", backref="funciones")
    funcion = relationship("Funcion", backref="roles")

