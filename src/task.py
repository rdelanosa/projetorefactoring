from abc import ABC, abstractmethod


class Task(ABC):
    """
    Classe abstrata base de todas as tarefas da pipeline.
    """

    @abstractmethod
    def execute(self):
        pass
