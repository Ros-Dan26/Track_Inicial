import time 
import functools

def retry(
        retries = 3,
        backoff= 1.0,
        exceptions = (Exception,)
):
    def decorador(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            delay = backoff

            for intento in range(1, retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    if intento == retries:
                        raise

                    print(
                        f"Intento {intento} fallo ({e})."
                        f"Reintentando en {delay:.1f}s..."
                    )
                    time.sleep(delay)
                    delay *= 2
                
        return wrapper
    return decorador




@retry(retries=4, backoff=0.5)
def operacion_inestable():
    import random
    if random.random() < 0.7:
        raise ValueError("Fallo aleatorio")
    return "Exito"

print(operacion_inestable())