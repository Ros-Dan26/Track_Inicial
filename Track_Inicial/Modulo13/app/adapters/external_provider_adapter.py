from app.strategies.price_strategies import PrincingStrategy

class ExternalProviderAdapter:
    def __init__(self, provider):
        self.provider = provider

    def calculate(self, base_price: float) -> float:
        return self.provider.get_final_price(base_price)