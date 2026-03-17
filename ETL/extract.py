# 1º → ETL
# Começa por aqui. Gera o CSV com erros, trata e limpa, salva o CSV limpo. Valida se os dados estão certos antes de qualquer coisa.
# 2º → Banco de dados
# Cria o init.sql com o CREATE TABLE baseado nos campos que saíram do ETL. Sobe o Postgres via Docker e confirma que a tabela foi criada.
# 3º → Load
# Faz o script que pega o CSV limpo e insere no banco. Confirma que os dados estão lá com um SELECT simples.
# 4º → API
# Só agora você começa a API. Nessa ordem: model → service → route. Testa cada endpoint no Postman conforme for criando.
# 5º → Docker completo
# Com tudo funcionando localmente, escreve o Dockerfile da API e o docker-compose com os 3 serviços juntos.
# 6º → Airflow
# Por último, orquestra o fluxo ETL → Load dentro de uma DAG.

import pandas as pd
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

path_name = Path(__file__).parent.parent / 'data' / 'dados_ficticios.csv'

# type hint
def extract_csv(filepath: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(filepath, sep=';', quotechar='"', on_bad_lines='warn')
    
        if df.empty:
            logging.warning('Nenhum dado retornado')
            return pd.DataFrame()
        
        logging.info('Extract concluído com sucesso') 
        return df
        
    except FileNotFoundError:
        logging.error(f'Arquivo não encontrado: {filepath}')
        return pd.DataFrame()
        





