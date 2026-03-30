from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime, timezone
from database import Base

class Contato(Base):
    __tablename__ = "contatos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False)
    telefone = Column(String(20), nullable=True)
    mensagem = Column(Text, nullable=False)
    data_criacao = Column(DateTime, default=lambda: datetime.now(timezone.utc))