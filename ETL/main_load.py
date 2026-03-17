from load import load
from pathlib import Path
import pandas as pd

path_clean = Path(__file__).parent.parent / 'data' / 'dados_limpos.csv'

df = pd.read_csv(path_clean, sep=';', encoding='utf-8')
load(df)