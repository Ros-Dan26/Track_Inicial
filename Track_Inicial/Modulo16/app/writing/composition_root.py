from app.aplication.use_cases.create_order import CreateOrder
from app.infrastructure.memory_uow import InMemoryUnitOfWork
from app.infrastructure.presenter_json import JsonOrderPresenter
from app.aplication.handlers.order_created_handler import OrderCreatedHandler

uow = InMemoryUnitOfWork
presenter = JsonOrderPresenter

use_case = CreateOrder(uow, presenter)

events = use_case.execute(1, "Clean Architecture Order")

handler = OrderCreatedHandler()

for event in events:
    handler.handle(event)

print(presenter.response)