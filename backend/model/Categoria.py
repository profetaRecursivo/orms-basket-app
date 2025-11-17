from sqlalchemy import Column, Integer, String
from backend.model import Base


class Categoria(Base):
    __tablename__ = "Categoria"
    __table_args__ = {"schema": "public"}

    id_categoria = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(30))
