import time
from contextlib import contextmanager

@contextmanager
def temportizador(nombre="Bloque"):
    inicio = time.perf_counter()
    try:
        yield
    finally:
        fin = time.perf_counter()
        duracion = fin - inicio
        print(f"{nombre} ejecutado en {duracion: .4f} segundos ")


with temportizador("Proceso pesado"):
    time.sleep(1.2)