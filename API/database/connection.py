from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv(Path(__file__).parent.parent.parent /'.env')

def get_engine():
    user = os.getenv('POSTGRES_USER')
    password = os.getenv('POSTGRES_PASSWORD')
    db = os.getenv('POSTGRES_DB')
    host = os.getenv('POSTGRES_HOST', 'localhost')
    port = os.getenv('POSTGRES_PORT', '5433')

    return create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}')

engine = get_engine()
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# if __name__ == '__main__':
#     try:
#         conn = engine.connect()
#         print('Conectou no banco!')
#         conn.close()
#     except Exception as e:
#         print(f'Erro: {e}')