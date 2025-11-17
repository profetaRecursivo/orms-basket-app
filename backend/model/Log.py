from sqlalchemy import Column, Integer, String, DateTime, JSON
from datetime import datetime
from backend.model import Base


class Log(Base):
    __tablename__ = "Log"
    __table_args__ = {"schema": "public"}

    id_log = Column(Integer, primary_key=True, autoincrement=True)
    user = Column(String(50)) 
    tabla = Column(String(70))
    operacion = Column(String(10))
    dato_viejo = Column(JSON, nullable=True)
    dato_nuevo = Column(JSON, nullable=True)
    pid = Column(Integer)
    fecha_hora = Column(DateTime, default=datetime.now)