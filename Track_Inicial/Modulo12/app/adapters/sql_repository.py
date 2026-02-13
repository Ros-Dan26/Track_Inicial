from sqlalchemy.or import Session
from app.domain.order import Order
from app.adapters.sql_models import OrderModel

class SqlOrderRepository:
    def __init__(self, session: Session):
        self.session = session

    def add(self, order: Order) -> None:
        model = OrderModel(id=order.id, description=order.description)
        self.session.add(model)
        self.session.commit()

    def get(self, order_id: int) -> Order | None:
        model = self.session.get(OrderModel, order_id)
        if not model:
            return None
        return Order(id=model.id, description=model.description)
    
    def list(self):
        models = self.session.query(OrderModel).all()
        return [Order(id=m.id, description=m.description) for m in models]
    