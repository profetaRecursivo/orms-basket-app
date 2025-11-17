from sqlalchemy import Column, Integer, String
from backend.model import Base


class UserN(Base):
    __tablename__ = "UserN"
    __table_args__ = {"schema": "public"}

    id_userN = Column(Integer, primary_key=True, autoincrement=True)
    user = Column(String(100))
    password = Column(String(255))