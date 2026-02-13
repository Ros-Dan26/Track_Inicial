from typing import Protocol
from app.domain.order import Order

class NotificationPort(Protocol):
    def notify_order_created(self, order: Order) -> None:
        ...