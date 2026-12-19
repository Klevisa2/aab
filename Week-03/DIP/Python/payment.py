from abc import ABC, abstractmethod

class PaymentProvider(ABC):
    @abstractmethod
    def pay(self, amount_cents: int) -> bool:
        pass

class AcceptingPaymentProvider(PaymentProvider):
    def pay(self, amount_cents: int) -> bool:
        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")
        return True

class DecliningPaymentProvider(PaymentProvider):
    def pay(self, amount_cents: int) -> bool:
        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")
        return False
