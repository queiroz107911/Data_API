import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from pathlib import Path
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

load_dotenv(Path(__file__).parent.parent /'.env')

def get_engine():
    user = os.getenv('POSTGRES_USER')
    password = os.getenv('POSTGRES_PASSWORD')
    db = os.getenv('POSTGRES_DB')
    host = os.getenv('POSTGRES_HOST', 'localhost')
    port = os.getenv('POSTGRES_PORT', '5432')
    
    return create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}')


def load(df: pd.DataFrame) -> None:
    try:
        engine = get_engine()
        
        df.to_sql(
            name='funcionarios',
            con=engine,
            if_exists='replace',
            index=False
        )
        
        logging.info(f'{len(df)} registros inseridos na tabela funcionarios')
        
    except Exception as e:
        logging.error(f'Erro ao inserir no banco: {e}')

