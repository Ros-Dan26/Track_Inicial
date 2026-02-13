from typing import Protocol
from app.domain.order import Order

class OrderPresenter(Protocol):
    def present(self, order: Order) -> None: ...