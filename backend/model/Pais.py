from sqlalchemy import Column, Integer, String
from backend.model import Base


class Pais(Base):
    __tablename__ = "Pais"
    __table_args__ = {"schema": "public"}

    id_pais = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(30))

