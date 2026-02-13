import pytest 
from app.order import calcular_total

def test_total_basico():
    items = [
        {"precio": 100, "cantidad":2},
        {"precio": 50, "cantidad":1},
    ]

    total = calcular_total(items, descuento=0.1, impuesto=0.2)

    assert round(total, 2) == 272.25