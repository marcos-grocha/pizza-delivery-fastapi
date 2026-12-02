from sqlalchemy import Column, Integer, String, Boolean
from src.infrastructure.config.database import Base

class UsuarioModel(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String)
    email = Column(String, nullable=False, unique=True)
    senha = Column(String)
    ativo = Column(Boolean)
    admin = Column(Boolean, default=False)
