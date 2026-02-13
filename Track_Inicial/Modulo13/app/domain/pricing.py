from app.strategies.price_strategies import PrincingStrategy

class PriceService:
    def __init__(self, strategy: PrincingStrategy):
        self.strategy = strategy

    def get_price(self, base_price: float) -> float:
        if base_price < 0:
            raise ValueError("Precio invalido")
        return self.strategy.calculate(base_price)