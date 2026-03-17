from sqlalchemy import Column, Integer, String, Float, Date
from sqlalchemy.orm import DeclarativeBase
from pydantic import BaseModel
from database.connection import Base
from pydantic import BaseModel
from datetime import date
from typing import Optional


# define como a tabela funcionarios se parece no banco, espelho da tabela no banco via SQLAlchemy
class Funcionario(Base):
    __tablename__ = 'funcionarios'
    id = Column(Integer, primary_key=True)
    nome = Column(String)
    email = Column(String)
    cidade = Column(String)
    departamento = Column(String)
    data_nascimento = Column(Date)
    salario = Column(Float)
    ativo = Column(String)
    telefone = Column(String)

# o que a API vai retornar em JSON via Pydantic
# Optional nos campos não críticos significa que podem vir nulos
class FuncionarioSchema(BaseModel):
    id: int
    nome: str
    email: str
    cidade: Optional[str]
    departamento: Optional[str]
    data_nascimento: Optional[date]
    salario: Optional[float]
    ativo: Optional[str]
    telefone: Optional[str]

# diz pro Pydantic aceitar objetos do SQLAlchemy
class Config:
        from_attributes = True