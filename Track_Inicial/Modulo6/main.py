import logging
from conf_logging import configurar_logging
from leer import leer_csv
from metricas import calcular_metricas
from exportar import exportar_json


def main():
    configurar_logging()
    logger_main = logging.getLogger("main")

    ruta_csv = "datos.csv"
    ruta_json = "metricas.json"

    logger_main.info("Inicio del proceso de ingesta")

    datos = leer_csv(ruta_csv)
    metricas = calcular_metricas(datos)
    exportar_json(metricas, ruta_json)

    logger_main.info("Proceso finalizado correctamente")


if __name__ == "__main__":
    main()
