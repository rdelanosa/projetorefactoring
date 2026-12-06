class Pipeline:

    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def run(self):
        """Executa as tarefas em ordem e interrompe na primeira falha.

        Retorna True se todas foram concluídas, False caso contrário.
        """

        for task in self.tasks:

            nome = type(task).__name__

            try:
                task.execute()

            except Exception as e:
                print(f"Erro durante execução de {nome}: {e}")
                print("Pipeline interrompida.")
                return False

        return True
