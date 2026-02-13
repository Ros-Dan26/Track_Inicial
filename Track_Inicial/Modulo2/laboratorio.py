import json 
from collections import defaultdict


def leer_json(ruta_archivo):
    try: 
        with open(ruta_archivo, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"El archivo no existe: {ruta_archivo}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Error de formato JSON: {e}")
    

def filtrar_datos(datos, categoria_objetivo):
    if not isinstance(datos, list):
        raise TypeError("El JSON debe contener una lista de objetos")
    
    return[
        item for item in datos
        if item.get("categoria") == categoria_objetivo
    ]


def agregar_por_categoria(datos):
    agregados = defaultdict(float)

    for item in datos:
        try:
            categoria = item["categoria"]
            valor = float(item["valor"])
            agregados[categoria] += valor

        except KeyError as e:
            print(f"Registro invalido, falta la clave {e}: {item}")

        except (TypeError, ValueError):
            print(f"Valor invalido en registro: {item}")
        
    return dict(agregados)


def main():
    ruta = "datos.json"

    try:
        datos = leer_json(ruta)

        datos_filtrados = filtrar_datos(datos, "A")

        resultado = agregar_por_categoria(datos_filtrados)

        print("Resultado final: ")
        print(resultado)
    
    except Exception as e:
        print(f"Error general: {e}")

if __name__ == "__main__":
    main()
