from models import Plan


class PricingService:

    def calculate_price(self, price_cents: int, plan: Plan) -> int:
        if price_cents < 0:
            raise ValueError("Price cannot be negative")

        if plan == Plan.STUDENT:
            return price_cents * 90 // 100

        return price_cents