class NoDiscount:

    def calculate(self, price_cents: int) -> int:
        return price_cents


class PercentageDiscount:

    def __init__(self, percentage: int):
        if percentage < 0 or percentage > 100:
            raise ValueError("Invalid discount percentage")

        self.percentage = percentage

    def calculate(self, price_cents: int) -> int:
        return price_cents * (100 - self.percentage) // 100