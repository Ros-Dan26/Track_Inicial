from app.domain.order import Order
from app.aplication.ports.unit_of_work import UnitOfWork
from app.aplication.ports.presenter import OrderPresenter

class CreateOrder:
    def __init__(self, uow: UnitOfWork, presenter: OrderPresenter):
        self.uow = uow
        self.presenter = presenter

    def execute(self, order_id: int, description: str):
        with self.uow:
            order = Order(order_id, description)
            order.mark_created()

            self.uow.orders.add(order)
            self.uow.commit()

        self.presenter.present(order)

        return order.events