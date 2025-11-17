from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class Sesion(Base):
    __tablename__ = "Sesion"
    __table_args__ = {"schema": "public"}

    id_sesion = Column(Integer, primary_key=True, autoincrement=True)
    PID = Column(Integer)
    active = Column(Boolean)
    id_userN = Column(Integer, ForeignKey("public.UserN.id_userN"))

    # Relaciones
    usuario = relationship("UserN", backref="sesiones")

