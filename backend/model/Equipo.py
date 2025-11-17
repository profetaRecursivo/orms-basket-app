from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Equipo(Base):
    __tablename__ = "Equipo"
    __table_args__ = {"schema": "public"}

    id_equipo = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(30))
    id_categoria = Column(Integer, ForeignKey("public.Categoria.id_categoria"))

    # Relaciones
    categoria = relationship("Categoria", backref="equipos")

