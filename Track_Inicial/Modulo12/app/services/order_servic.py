from app.domain.order import Order
from app.ports.order_repository import OrderRepository

class OrderService:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def create_order(self, order_id: int, description: str) -> Order:
        order = Order(id=order_id, description=description)
        return order
    
    def get_order(self, order_id: int) -> Order | None:
        return self.repository.get(order_id)
    
    def list_orders(self):
        return self.repository.list()   