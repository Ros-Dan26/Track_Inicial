from dataclasses import dataclass, field
from typing import List
from app.domain.events import OrderCreated

@dataclass
class Order:
    id: int
    description: str
    _events: List[object] = field(default_factory=list)

    def mark_created(self):
        self._events.append(OrderCreated(order_id=self.id))

    @property
    def events(self):
        return self._events