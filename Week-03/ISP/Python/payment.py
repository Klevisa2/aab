class PaymentProvider:
    def pay(self, amount_cents: int) -> bool:
        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")
        return True
