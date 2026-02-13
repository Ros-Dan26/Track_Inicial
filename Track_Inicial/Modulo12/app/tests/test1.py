import pytest
from app.services.order_servic import OrderService
from app.adapters.memory_repository import InMemoryOrderRepository

@pytest.mark.parametrize("repo_factory", [
    lambda: InMemoryOrderRepository(),
])
def test_lsp(repo_fatory):
    repo = repo_fatory()
    service = OrderService(repo)

    service.create_order(1, "Test")
    order = service.get_order(1)

    assert order is not None
    assert order.description == "Test"