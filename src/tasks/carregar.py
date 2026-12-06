import pandas as pd

from config import ARQUIVO_SAIDA, ENCODING
from observer.cliente import Cliente
from observer.produto_apple import ProdutoApple
from task import Task
from utils.decorators import medir_tempo


class Carregar(Task):

    @medir_tempo("Carregar")
    def execute(self):

        print("Executando tarefa: Carregar")

        clientes = pd.read_csv(ARQUIVO_SAIDA, encoding=ENCODING)

        iphone17 = ProdutoApple("Apple iPhone 17 Pro Max")

        for _, linha in clientes.head(15).iterrows():

            cliente = Cliente(linha["nome"], linha["email"])

            iphone17.attach(cliente)

        iphone17.disponibilizar()

        print("\nTarefa Carregar finalizada com sucesso.")
