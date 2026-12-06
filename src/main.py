import argparse
import sys

from pipeline import Pipeline

from tasks.extrair import Extrair
from tasks.transformar import Transformar
from tasks.carregar import Carregar

from utils.logger import configurar_logger

# Ordem de execução da pipeline (Extração -> Transformação -> Carga)
TAREFAS = {
    "extrair": Extrair,
    "transformar": Transformar,
    "carregar": Carregar,
}


def ler_argumentos():

    parser = argparse.ArgumentParser(
        description="Pipeline ETL: Extrair -> Transformar -> Carregar."
    )

    parser.add_argument(
        "tarefas",
        nargs="*",
        metavar="tarefa",
        help=(
            "Tarefas a executar: "
            f"{', '.join(TAREFAS)}. "
            "Sem argumentos, executa a pipeline completa. "
            "Usado pelas etapas do dvc.yaml."
        ),
    )

    args = parser.parse_args()

    invalidas = [t for t in args.tarefas if t not in TAREFAS]

    if invalidas:
        parser.error(
            f"tarefa(s) desconhecida(s): {', '.join(invalidas)}. "
            f"Opções: {', '.join(TAREFAS)}"
        )

    return args.tarefas or list(TAREFAS)


def main():

    tarefas = ler_argumentos()

    configurar_logger()

    pipeline = Pipeline()

    for nome in tarefas:
        pipeline.add_task(TAREFAS[nome]())

    sucesso = pipeline.run()

    sys.exit(0 if sucesso else 1)


if __name__ == "__main__":
    main()
