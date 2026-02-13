import csv
import logging
from typing import List, Dict


logger = logging.getLogger("ingestion")

def leer_csv(ruta: str) -> List[Dict]:
    datos = []

    try: 
        with open(ruta, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            if not reader.fieldnames:
                raise ValueError("El CSV no tiene encabezados")
            
            for fila in reader:
                try:
                    fila["valor"] = float(fila["valor"])
                    datos.append(fila)

                except (KeyError, ValueError):
                    logger.warning(f"Fila invalida ignorada: {fila}")
            
            logger.info(f"CSV leido correctamente ({len(datos)} registros)")
            return datos

    except FileNotFoundError:
        logger.error(f"Archivo no encontrado: {ruta}")
        raise

    except Exception as e:
        logger.exception("Error inesperado leyendo el CSV")
        raise
