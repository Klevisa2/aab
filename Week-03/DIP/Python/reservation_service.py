from models import Course, Student, ReservationResult
from payment import PaymentProvider

class ReservationService:
    def __init__(self, payment_provider: PaymentProvider):
        self.payment_provider = payment_provider
        self.payments = []
        self.reservations = []
        self.notifications = []

    def reserve(self, student: Student, course: Course, amount_cents: int) -> ReservationResult:
        if course.available_seats <= 0:
            return ReservationResult("FULL", student.name, 0)

        if amount_cents <= 0:
            raise ValueError("Payment amount must be positive")

        payment_accepted = self.payment_provider.pay(amount_cents)

        if not payment_accepted:
            return ReservationResult("PAYMENT_DECLINED", student.name, 0)

        course.available_seats -= 1
        self.payments.append({
            "student": student.name,
            "amount_cents": amount_cents
        })
        self.reservations.append(student.name)
        self.notifications.append(f"Reservation confirmed for {student.name}")

        return ReservationResult("CONFIRMED", student.name, amount_cents)
