from kaggle.api.kaggle_api_extended import KaggleApi
from pathlib import Path
import pandas as pd
import os

# --- Ajuste o ID do seu Dataset ---
# Formato: seu_usuario/nome-do-dataset
DATASET_ID = 'kelvyngustavohumanes/ecommerce-consolidado-q3-2025'

# 1. Define a pasta de destino 'data_raw' dentro do diretório atual.
DOWNLOAD_DIR = Path.cwd() / 'data_raw'

# A API do Kaggle requer o caminho como string
DOWNLOAD_PATH_STR = str(DOWNLOAD_DIR) 

# 2. Autenticar (usa o arquivo kaggle.json)
api = KaggleApi()
api.authenticate()

# 3. Criar a pasta de destino
# parents=True cria diretórios pais, exist_ok=True evita erro se já existir
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
print(f"Pasta de destino criada/verificada: {DOWNLOAD_DIR}")

# 4. Baixar e Descompactar (os 13 arquivos serão salvos em ./data_raw/)
print(f"Iniciando download e descompactação de {DATASET_ID}...")
api.dataset_download_files(
    DATASET_ID, 
    path=DOWNLOAD_PATH_STR, 
    unzip=True  # Esta linha faz a descompactação automática
)

print("\nDownload e descompactação concluídos! Os arquivos estão na pasta 'data_raw'.")
print("=======================================================\n")

# 5. Exemplo de Carregamento de um dos arquivos
NOME_ARQUIVO = 'amazon_vendas_Q3_2025.csv'
caminho_csv = DOWNLOAD_DIR / NOME_ARQUIVO 

if caminho_csv.is_file():
    df_amazon = pd.read_csv(caminho_csv)
    
    print(f"Arquivo carregado com sucesso no Pandas: {NOME_ARQUIVO}")
    print(f"Total de linhas: {len(df_amazon)}")
    print(df_amazon.head(2))
else:
    print(f"Erro: Arquivo {NOME_ARQUIVO} não encontrado. Verifique se o nome está correto.")