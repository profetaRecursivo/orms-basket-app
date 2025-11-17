from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Funcion_UI(Base):
    __tablename__ = "Funcion_UI"
    __table_args__ = {"schema": "public"}

    id_funcion = Column(
        Integer,
        ForeignKey("public.Funcion.id_funcion"),
        primary_key=True,
        nullable=False,
    )
    id_UI = Column(
        Integer, ForeignKey("public.UI.id_UI"), primary_key=True, nullable=False
    )
    active = Column(Boolean)

    # Relaciones
    funcion = relationship("Funcion", backref="uis")
    ui = relationship("UI", backref="funciones")

