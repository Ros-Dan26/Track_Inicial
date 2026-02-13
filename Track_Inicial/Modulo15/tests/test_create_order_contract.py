import pytest
from app.use_cases.create_order import CreateOrder
from app.adapters.memory_repository import InMemoryOrderRepository

@pytest.mark.parametrize("repo_factory", [
    lambda: InMemoryOrderRepository(),
])
def test_repository_contract(repo_factory):
    repo = repo_factory()

    class DummyNotifier:
        def notify_order_created(self, order):
            pass

    use_case = CreateOrder(repo, DummyNotifier())

    order = use_case.execute(1, "Test Order")
    assert repo.get(1) is not None
    assert repo.get(1).description == "Test Order"

