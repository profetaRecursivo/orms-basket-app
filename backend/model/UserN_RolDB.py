from sqlalchemy import Column, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from backend.model import Base


class UserN_RolDB(Base):
    __tablename__ = "UserN_RolDB"
    __table_args__ = {"schema": "public"}

    id_userN = Column(
        Integer, ForeignKey("public.UserN.id_userN"), primary_key=True, nullable=False
    )
    id_rol = Column(
        Integer, ForeignKey("public.RolDB.id_rol"), primary_key=True, nullable=False
    )
    active = Column(Boolean)

    # Relaciones
    usuario = relationship("UserN", backref="roles_db")
    rol_db = relationship("RolDB", backref="usuarios")

