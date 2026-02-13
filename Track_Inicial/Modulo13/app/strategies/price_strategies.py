from typing import Protocol

class PrincingStrategy(Protocol):
    def calculate(self, base_price: float) -> float:
        ...
    
class RegularPricing:
    def calculate(self, base_price: float) -> float:
        return base_price
    
class DiscountPricing:
    def __init__(self, discount: float):
        self.discount = discount

    def calculate(self, base_price: float) -> float:
        return base_price * (1 - self.discount)
    
class PremiumPricing:
    def calculate(self, base_price: float) -> float:
        return base_price * 1.20
    
    