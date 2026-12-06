import pandas as pd

from config import ARQUIVO_SAIDA, ARQUIVO_STAGE, ENCODING
from task import Task
from utils.decorators import medir_tempo


class Transformar(Task):

    @medir_tempo("Transformar")
    def execute(self):

        print("Executando tarefa: Transformar")

        df = pd.read_csv(ARQUIVO_STAGE, encoding=ENCODING)

        total_inicial = len(df)

        # A mesma pessoa pode desejar vários produtos (linhas com ids
        # diferentes). Duplicidade real = mesmo e-mail + mesmo produto.
        df = df.drop_duplicates(subset=["email", "produto"])

        df = df[
            df["produto"].str.contains(
                "iphone|apple|airpods",
                case=False,
                na=False
            )
        ]

        df.to_csv(ARQUIVO_SAIDA, index=False, encoding=ENCODING)

        print(
            f"Registros: {total_inicial} -> {len(df)} "
            "após remover duplicidades e filtrar produtos."
        )
        print("Tarefa Transformar finalizada com sucesso.")
