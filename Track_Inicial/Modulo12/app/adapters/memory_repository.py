from typing import Dict, List
from app.domain.order import Order

class InMemoryOrderRepository:
    def __init__(self):
        self._data: Dict[int, Order] = {}

    def add(self, order: Order) -> None:
        self._data[order.id] = order

    def get(self, order_id: int) -> Order | None:
        return self._data.get(order_id)
    
    def list(self) -> List[Order]:
        return list(self._data.values())