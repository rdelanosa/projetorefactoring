from pathlib import Path

# src/config.py -> parent = src -> parent.parent = raiz do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

ARQUIVO_ENTRADA = DATA_DIR / "clientes.csv"
ARQUIVO_STAGE = DATA_DIR / "stage.csv"
ARQUIVO_SAIDA = DATA_DIR / "output.csv"
ARQUIVO_LOG = LOGS_DIR / "execucao.log"

# utf-8-sig lê e grava UTF-8 com BOM (abre com acentos corretos no Excel)
ENCODING = "utf-8-sig"
MIN_REGISTROS = 10000
