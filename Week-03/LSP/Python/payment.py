from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount_cents: int) -> bool:
        pass

    def validate_amount(self, amount_cents: int) -> None:
        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")

class Card(PaymentMethod):
    def pay(self, amount_cents: int) -> bool:
        self.validate_amount(amount_cents)
        return True

class Voucher(PaymentMethod):
    def pay(self, amount_cents: int) -> bool:
        self.validate_amount(amount_cents)
        return True
