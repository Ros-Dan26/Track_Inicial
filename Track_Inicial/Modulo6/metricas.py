from collections import defaultdict
from typing import List, Dict
import logging


logger_metrics = logging.getLogger("metrics")

def calcular_metricas(datos: List[Dict]) -> Dict:
    total_registros = len(datos)
    suma_total = 0.0
    por_categoria = defaultdict(float)

    for item in datos:
        valor = item["valor"]
        categoria = item.get("categoria", "DESCONOCIDA")

        suma_total += valor
        por_categoria[categoria] += valor

    promedio = suma_total / total_registros if total_registros else 0

    logger_metrics.debug(f"Suma total: {suma_total}")
    logger_metrics.debug(f"Promedio: {promedio}")

    return{
        "total_registros": total_registros,
        "suma_total": round(suma_total, 2),
        "promedio": round(promedio, 2),
        "por_categoria": dict(por_categoria),
    }