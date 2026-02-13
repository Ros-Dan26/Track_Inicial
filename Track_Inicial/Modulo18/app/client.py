import requests
from typing import List
from models import Order, OrderCreate

class OrdersClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def list_orders(self) -> List[Order]:
        response = requests.get(f"{self.base_url}/orders")
        response.raise_for_status()
        return [Order(**order) for order in response.json()]
    
    def create_order(self, order: OrderCreate) -> Order:
        response = requests.post(
            f"{self.base_url}/orders",
            json=order.model_dump()
        )
        response.raise_for_status()
        return Order(**response.json())
    
    def delete_order(self, order_id: int) -> None:
        reponse = requests.delete(f"{self.base_url}/orders/{order_id}")
        reponse.raise_for_status()