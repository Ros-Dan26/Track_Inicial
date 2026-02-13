from app.domain.events import OrderCreated

class OrderCreatedHandler:
    def handle(self, event: OrderCreated):
        print(f"Order {event.order_id} was created!")