from sqlalchemy import Column, Integer, String
from backend.model import Base


class UI(Base):
    __tablename__ = "UI"
    __table_args__ = {"schema": "public"}

    id_UI = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String(30))

