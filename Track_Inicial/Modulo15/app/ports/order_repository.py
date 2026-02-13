from typing import Protocol
from app.domain.order import Order

class OrderRepository(Protocol):
    def add(self, order: Order) -> None:
        ...

    def get(self, order_id: int) -> Order | None:
        ...

        