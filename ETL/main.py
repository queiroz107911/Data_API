from extract import extract_csv
from transform import transform
from pathlib import Path

path_name = Path(__file__).parent.parent / 'data' / 'dados_ficticios.csv'
output_path = Path(__file__).parent.parent / 'data' / 'dados_limpos.csv'

df_raw = extract_csv(str(path_name))
df_clean = transform(df_raw)

print(df_clean.head())
print(df_clean.shape)

df_clean.to_csv(output_path, index=False, sep=';', quotechar='"', encoding='utf-8')

