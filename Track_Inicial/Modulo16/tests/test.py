from app.aplication.use_cases.create_order import CreateOrder
from app.infrastructure.memory_uow import InMemoryUnitOfWork
from app.infrastructure.presenter_json import JsonOrderPresenter
from app.aplication.handlers.order_created_handler import OrderCreatedHandler

def test_create_order_emits_event():
    uow = InMemoryUnitOfWork()
    presenter = JsonOrderPresenter

    use_case = CreateOrder(uow, presenter)
    events = use_case.execute(1, "Test")

    assert len(events) == 1
    assert events[0].order_id == 1