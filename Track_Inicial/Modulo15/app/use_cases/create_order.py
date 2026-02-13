from app.domain.order import Order
from app.ports.order_repository import OrderRepository
from app.ports.notification_port import NotificationPort

class CreateOrder:
    def __init__(
            self,
            repository: OrderRepository,
            notifier: NotificationPort,
    ):
        self.repository = repository
        self.notifier = notifier

    def execute(self, order_id: int, description: str) -> Order:
        if not description:
            raise ValueError("Description required")
        
        order = Order(id=order_id, description=description)

        self.repository.add(order)
        self.notifier.notify_order_created(order)

        return order