# Cliente httpx con timeouts y reintentos
import httpx
import time
import logging
from typing import Iterable


logger = logging.getLogger("http_client")

class HttpClient:
    def __init__(
            self,
            timeout: float = 10.0,
            retries: int = 3,
            backoff: float = 1.0,
            retry_statuses: Iterable[int] = (500, 502, 503, 504),
        ):
        self.timeout = timeout
        self.retries = retries
        self.backoff = backoff
        self.retry_statuses = set(retry_statuses)

        self.client = httpx.Client(
            timeout=httpx.Timeout(timeout),
            follow_redirects=True
        )

    def get(self, url: str, **kwargs) -> httpx.Response:
        delay = self.backoff

        for intento in range(1, self.retries + 1):
            try:
                response = self.client.get(url, **kwargs)

                if response.status_code in self.retry_statuses:
                    raise httpx.HTTPError(
                        f"Status retryable: {response.status_code}",
                        request=response.request,
                        response = response
                    )
                
                return response
            
            except (httpx.RequestError, httpx.HTTPStatusError) as e:
                if intento == self.retries:
                    logger.error(f"Fallo definitivamente GET {url}")
                    raise

                logger.warning(
                    f"Intento {intento} fallo ({e})."
                    f"Reintentando en {delay:.1f}s..."
                )

                time.sleep(delay)
                delay *= 2

    def close (self):
        self.client.close()


# Descarga por streaming a disco
def descargar_streaming(
        client: HttpClient,
        url: str,
        ruta_destino: str,
        chunk_size: int = 8192,
    ):
    logger.info(f"Iniciando descarga: {url}")

    with client.client.stream("GET", url) as response:
        response.raise_for_status()

        with open(ruta_destino, "wb") as f:
            for chunk in response.iter_bytes(chunk_size=chunk_size):
                if chunk:
                    f.write(chunk)

    logger.info(f"Archivo descargado en: {ruta_destino}")

# Ejemplo
import logging

def configurar_loggin():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

def main():
    configurar_loggin()

    url = "http://speed.hetzer.de/100MB.bin"
    destino = "archivo.bin"

    client = HttpClient(
        timeout=15,
        retries=4,
        backoff=1
    )

    try:
        descargar_streaming(client, url, destino)
    finally:
        client.close()

if __name__ == "__main__":
    main()
    