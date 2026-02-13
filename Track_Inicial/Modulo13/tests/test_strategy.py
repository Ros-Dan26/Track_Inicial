from app.domain.pricing import PriceService
from app.strategies.price_strategies import (
    RegularPricing,
    DiscountPricing,
    PremiumPricing
)

def test_regular_priciong():
    service = PriceService(RegularPricing())
    assert service.get_price(100) == 100

def test_discount_pricing():
    service = PriceService(DiscountPricing(0.1))
    assert service.get_price(100) == 90

def test_premium_pricing():
    service = PriceService(PriceService())
    assert service.get_price(100) == 120    