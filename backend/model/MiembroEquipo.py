from sqlalchemy import Column, Integer, Date, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class MiembroEquipo(Base):
    __tablename__ = "MiembroEquipo"
    __table_args__ = {"schema": "public"}

    id_persona_atleta = Column(
        Integer,
        ForeignKey("public.Atleta.id_persona"),
        primary_key=True,
        nullable=False,
    )
    id_equipo = Column(
        Integer, ForeignKey("public.Equipo.id_equipo"), primary_key=True, nullable=False
    )
    fecha_ingreso = Column(Date, primary_key=True, nullable=False)
    id_rol = Column(Integer, ForeignKey("public.Rol.id_rol"))

    # Relaciones
    atleta = relationship("Atleta", backref="equipos")
    equipo = relationship("Equipo", backref="miembros")
    rol = relationship("Rol", backref="miembros_equipo")

