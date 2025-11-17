from sqlalchemy import Column, Integer, String
from backend.model import Base


class Funcion(Base):
    __tablename__ = "Funcion"
    __table_args__ = {"schema": "public"}

    id_funcion = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String)

