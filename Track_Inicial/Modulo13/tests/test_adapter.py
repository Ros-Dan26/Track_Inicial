from app.adapters.external_provider_adapter import ExternalProviderAdapter

class FakeExternal:
    def get_final_price(self, amount):
        return amount * 2
    
def test_external_adapter():
    adapter = ExternalProviderAdapter(FakeExternal())
    assert adapter.calculate(100) == 200

    