import pandas as pd
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

columns_to_drop = ['data_admissao', 'observacao']
normalize_columns_stripe = ['nome','email','cidade','departamento','data_nascimento','salario','ativo','telefone']
normalize_columns_title = ['nome','cidade','ativo','departamento']
remove_duplicates = ['id','email']
critical_columns = ['id', 'nome', 'email', 'salario']

def drop_columns(df:pd.DataFrame) -> pd.DataFrame:
    logging.info(f"Removendo colunas: {columns_to_drop}")

    df = df.drop(columns=columns_to_drop)
    logging.info(f"\n Colunas removidas - {len(df.columns)} colunas restantes")
    
    return df

def padronizar_texto(df: pd.DataFrame) -> pd.DataFrame:

    logging.info('Iniciando padronização e tratando caracteres estranhos')
    for col in normalize_columns_stripe:
        df[col] = df[col].str.strip()

    for col in normalize_columns_title:
        df[col] = df[col].str.title()

    df['email'] = df['email'].str.lower()

    df['nome'] = df['nome'].str.replace(r'[^a-zA-ZÀ-ÿ\s]', '', regex=True)
    df['cidade'] = df['cidade'].str.replace(r'[^a-zA-ZÀ-ÿ\s]', '', regex=True)
    df['telefone'] = df['telefone'].str.replace(r'[^0-9]', '', regex=True)
    df['departamento'] = df['departamento'].str.replace(r'[^a-zA-ZÀ-ÿ\s]', '', regex=True)

    logging.info(f'Texto padronizado com sucesso !')
    return df

def remove_duplicatas(df: pd.DataFrame) -> pd.DataFrame:
    logging.info(f'Removendo duplicatas')
    print('remove_duplicates:', remove_duplicates)
    tamanho_antes = len(df)
    
    df = df.drop_duplicates()

    for col in remove_duplicates:
        df = df.drop_duplicates(subset=[col], keep='first')
    
    logging.info(f"{tamanho_antes - len(df)} linhas duplicadas removidas")
    return df

def corrigir_tipos(df: pd.DataFrame) -> pd.DataFrame:
    logging.info('Corrigindo tipos das colunas')

    df['salario'] = df['salario'].astype(str).str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
    df['salario'] = pd.to_numeric(df['salario'], errors='coerce')
    df['data_nascimento'] = pd.to_datetime(df['data_nascimento'], errors='coerce')
    
    logging.info('Colunas corrigidas')
    return df

def validar_regras(df: pd.DataFrame) -> pd.DataFrame:
    logging.info('Validando regras de negócio')
    tamanho_antes = len(df)

    df = df[df['salario'] > 0]

    df['ativo'] = df['ativo'].str.lower().str.strip()
    df['ativo'] = df['ativo'].str.normalize('NFKD').str.encode('ascii', errors='ignore').str.decode('utf-8')
    df = df[df['ativo'].isin(['sim', 'nao'])]

    logging.info(f"{tamanho_antes - len(df)} linhas removidas por regras de negócio")
    return df

def tratar_nulos(df: pd.DataFrame) -> pd.DataFrame:
    logging.info('Tratando valores nulos')
    tamanho_antes = len(df)

    # remove linhas com nulos em campos críticos
    df = df.dropna(subset=critical_columns)

    # substitui nulos nos demais campos por None (NULL no banco)
    df = df.where(pd.notna(df), other=None)

    logging.info(f"{tamanho_antes - len(df)} linhas removidas por nulos em campos críticos")
    logging.info('Nulos tratados')
    return df

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df = drop_columns(df)   
    df = remove_duplicatas(df)
    df = tratar_nulos(df)
    df = padronizar_texto(df)
    df = corrigir_tipos(df)
    df = validar_regras(df)
    
    logging.info('Transform concluído com sucesso')
    return df