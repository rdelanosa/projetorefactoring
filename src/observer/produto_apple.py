class ProdutoApple:

    def __init__(self, nome):

        self.nome = nome
        self.observers = []

    def attach(self, observer):

        if observer not in self.observers:
            self.observers.append(observer)

    def detach(self, observer):

        if observer in self.observers:
            self.observers.remove(observer)

    def notify(self):

        for observer in self.observers:
            observer.update(self)

    def disponibilizar(self):

        print(
            f"\n✅ Produto disponível: {self.nome}\n"
        )

        self.notify()
