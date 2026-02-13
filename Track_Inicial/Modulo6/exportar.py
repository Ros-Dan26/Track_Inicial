import json
import logging
from typing import List, Dict


logger_export = logging.getLogger("export")

def exportar_json(datos: Dict, ruta_salida: str):
    try:
        with open(ruta_salida, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4, ensure_ascii=False)

        logger_export.info(f"Resultados exportados a {ruta_salida}")

    except Exception:
        logger_export.exception("Error exportando a JSON")
        raise
