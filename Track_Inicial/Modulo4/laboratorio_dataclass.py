from dataclasses import dataclass, field
from functools import total_ordering

@total_ordering
@dataclass(frozen=True)
class Order:
    id: int
    precio_unitario: float
    cantidad: int
    descuento: float = 0.0
    total: float = field(init=False)

    def __post_init__(self):
        if self.cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        
        if not 0 <= self.descuento < 1:
            raise ValueError("El descuento debe estar entre 0 y 1")
        
        total_calculado = (self.precio_unitario * self.cantidad * (1 - self.descuento))
        
        object.__setattr__(self, "total", round(total_calculado,2))

    def __lt__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.total < other.total
    

o1 = Order(id=1, precio_unitario=100, cantidad=2)
o2 = Order(id=2, precio_unitario=50, cantidad=5, descuento=0.1)

print(o1.total)
print(o2.total)
print(o1 < o2)
print(sorted([o2, o1]))