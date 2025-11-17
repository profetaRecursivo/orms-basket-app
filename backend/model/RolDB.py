from sqlalchemy import Column, Integer, String
from backend.model import Base


class RolDB(Base):
    __tablename__ = "RolDB"
    __table_args__ = {"schema": "public"}

    id_rol = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(30))

