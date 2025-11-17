from sqlalchemy import Column, Integer, String
from backend.model import Base


class Rol(Base):
    __tablename__ = "Rol"
    __table_args__ = {"schema": "public"}

    id_rol = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(30))

