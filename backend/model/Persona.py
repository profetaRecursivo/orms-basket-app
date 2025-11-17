from sqlalchemy import Column, Integer, String, Date, CHAR, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Persona(Base):
    __tablename__ = "Persona"
    __table_args__ = {"schema": "public"}

    id_persona = Column(Integer, primary_key=True, autoincrement=True)
    nombres = Column(String(30))
    apellidos = Column(String(30))
    fecha_nacimiento = Column(Date)
    sexo = Column(CHAR(1))
    id_pais = Column(Integer, ForeignKey("public.Pais.id_pais"))

    # Relaciones
    pais = relationship("Pais", backref="personas")

