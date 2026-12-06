import pandas as pd

from config import (
    ARQUIVO_ENTRADA,
    ARQUIVO_STAGE,
    ENCODING,
    MIN_REGISTROS,
)
from task import Task
from utils.decorators import medir_tempo


class Extrair(Task):

    @medir_tempo("Extrair")
    def execute(self):

        print("Executando tarefa: Extrair")

        try:

            df = pd.read_csv(ARQUIVO_ENTRADA, encoding=ENCODING)

            if len(df) < MIN_REGISTROS:
                raise ValueError(
                    "O dataset deve possuir pelo menos "
                    f"{MIN_REGISTROS} registros."
                )

            print(f"Total de registros lidos: {len(df)}")

            ARQUIVO_STAGE.parent.mkdir(parents=True, exist_ok=True)
            df.to_csv(ARQUIVO_STAGE, index=False, encoding=ENCODING)

            print("Tarefa Extrair finalizada com sucesso.")

        except FileNotFoundError as erro:

            raise FileNotFoundError(
                f"Arquivo {ARQUIVO_ENTRADA} não encontrado."
            ) from erro

        except ValueError:

            raise

        except Exception as erro:

            raise Exception(f"Erro na extração: {erro}") from erro
