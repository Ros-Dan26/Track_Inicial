from hypothesis import given, strategies as st
from app.order import calcular_total

@given(
    precio=st.floats(min_value=0, max_value=1000),
    cantidad=st.integers(min_value=1, max_value=100),
    descuento=st.floats(min_value=0, max_value=0.5),
    impuesto=st.floats(min_value=0, max_value=0.5),
)
def test_total_nunca_negativo(precio, cantidad, descuento, impuesto):
    items = [{"precio": precio, "cantidad": cantidad}]
    total = calcular_total(items, descuento, impuesto)

    assert total >= 0