import logging
import time
from functools import wraps


def medir_tempo(nome_tarefa):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            inicio = time.time()

            try:

                resultado = func(*args, **kwargs)

                status = "OK"

                return resultado

            except Exception as e:

                status = f"ERRO - {str(e)}"

                raise

            finally:

                tempo = time.time() - inicio

                logging.info(
                    f"{nome_tarefa}: {status} - {tempo:.4f}s"
                )

        return wrapper

    return decorator
