from observer.observer import Observer


class Cliente(Observer):

    def __init__(self, nome, email):

        self.nome = nome
        self.email = email

    # Dois Cliente com o mesmo e-mail são o mesmo inscrito. Sem isso o
    # "observer not in self.observers" de ProdutoApple.attach compara por
    # identidade de objeto e a mesma pessoa seria notificada várias vezes.
    def __eq__(self, outro):

        if not isinstance(outro, Cliente):
            return NotImplemented

        return self.email == outro.email

    def __hash__(self):

        return hash(self.email)

    def update(self, produto):

        print(
            f"📱 Notificação enviada para "
            f"{self.nome} ({self.email}) "
            f"sobre o produto {produto.nome}"
        )
