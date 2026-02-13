def calcular_total(items, descuento=0.0, impuesto=0.0):
    if not 0 <= descuento < 1:
        raise ValueError("Descuento invalido")
    
    if not 0 <= impuesto < 1:
        raise ValueError("Impuesto invalido")
    
    subtotal = 0

    for item in items:
        precio = item["precio"]
        cantidad = item["cantidad"]

        if precio < 0 or cantidad < 0:
            raise ValueError("Valores negativos no permitidos")
        
        subtotal += precio * cantidad

    subtotal *= (1 - descuento)
    return subtotal * (1 + impuesto)

