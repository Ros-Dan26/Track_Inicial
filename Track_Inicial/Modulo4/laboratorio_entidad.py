from laboratorio_pydantic import OrderIn, OrderOut
from laboratorio_dataclass import Order

def order_in_to_entity(order_id: int, order_in: OrderIn) -> Order:
    return Order(
        id=order_id,
        precio_unitario = order_in.precio_unitario,
        cantidad = order_in.cantidad,
        descuento = order_in.descuento
    )

order_in = OrderIn(
    precio_unitario = 120,
    cantidad = 3,
    descuento = 0.15
)

order = order_in_to_entity(order_id=101, order_in=order_in)

order_out = OrderOut(
    id=order.id,
    total=order.total
)

print(order)