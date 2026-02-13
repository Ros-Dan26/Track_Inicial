def generar_lotes(iterale, tamaño_lote):

    if tamaño_lote <= 0:
        raise ValueError("El tamaño del lote debe ser mayor a 0")
    
    lote = []

    for item in iterale:
        lote.append(item)

        if len(lote) == tamaño_lote:
            yield lote
            lote = []

    if lote: 
        yield lote

datos = range (1, 15)

for lote in generar_lotes(datos, 4):
    print(lote)