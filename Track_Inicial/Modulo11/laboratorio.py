# Fetcher concurrente (Async + Semaforo)

import asyncio
import httpx
from typing import List

async def fetch(
        client: httpx.AsyncClient,
        url: str,
        semaphore: asyncio.Semaphore
):
    async with semaphore:
        response = await client.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    

async def fetch_all(urls: List[str], max_concurrent: int = 5):
    semaphore = asyncio.Semaphore(max_concurrent)

    async with httpx.AsyncClient() as client:
        tasks = [
            fetch(client, url, semaphore)
            for url in urls
        ]

        return await asyncio.gather(*tasks)
    
# Uso
urls = ["https://httpbin.org/delay/1"] * 10

async def main():
    results = await fetch_all(urls, max_concurrent=3)
    print(f"Descargados: {len(results)}")

asyncio.run(main())


# version sincrona 

import httpx

def fetch_sync(url: str):
    with httpx.Client() as client:
        response = client.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    

def fetch_all_sync(urls: List[str]):
    return [fetch_sync(url) for url in urls]



# Ejemplo CPU-bound

from concurrent.futures import ProcessPoolExecutor
import math

def calculo_pesado(n: int):
    total = 0
    for i in range(10_000_00):
        total += math.sqrt(i * n)
    return total
    

def ejecutar_cpu_bound():
    with ProcessPoolExecutor() as executor:
        resultados = list(
            executor.map(calculo_pesado, [1, 2, 3, 4])
        )
    return resultados
