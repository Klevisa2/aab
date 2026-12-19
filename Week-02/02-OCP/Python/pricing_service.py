from pricing_strategies import (
    NoDiscount,
    PercentageDiscount
)


class PricingService:

    def __init__(self):
        self.strategies = {
            "STANDARD": NoDiscount(),
            "STUDENT": PercentageDiscount(10),
            "PROFESSOR": PercentageDiscount(20),
            "ALUMNI": PercentageDiscount(15),
            "STAFF": PercentageDiscount(25)
        }

    def calculate_price(self, price_cents: int, plan: str) -> int:
        if price_cents < 0:
            raise ValueError("Price cannot be negative")

        strategy = self.strategies.get(plan, NoDiscount())

        return strategy.calculate(price_cents)