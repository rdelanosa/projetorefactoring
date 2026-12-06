import logging

from config import ARQUIVO_LOG, LOGS_DIR


def configurar_logger():

    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=ARQUIVO_LOG,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        encoding="utf-8"
    )
