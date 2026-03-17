from sqlalchemy.orm import Session
from models import Funcionario

def get_all(db: Session, page: int = 0, size: int = 10):
    offset = page * size
    return db.query(Funcionario).offset(offset).limit(size).all()

def get_by_id(db: Session, id: int):
    return db.query(Funcionario).filter(Funcionario.id == id).first()

def get_by_filter(db: Session, campo: str, valor: str, page: int = 0, size: int = 10):
    offset = page * size
    return db.query(Funcionario).filter(getattr(Funcionario, campo) == valor).offset(offset).limit(size).all()