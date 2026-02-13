class InMemoryOrderRepository:
    def __init__(self):
        self._data = {}

    def add(self, order):
        self._data[order.id] = order
    
    def get(self, order_id):
        return self._data.get(order_id)