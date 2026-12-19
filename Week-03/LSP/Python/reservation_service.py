from models import Course, Student, ReservationResult
from payment import PaymentMethod

class ReservationService:
    def __init__(self):
        self.payments = []
        self.reservations = []

    def reserve(self, student: Student, course: Course, payment_method: PaymentMethod, amount_cents: int) -> ReservationResult:
        if course.available_seats <= 0:
            return ReservationResult("FULL", student.name, 0)

        payment_method.pay(amount_cents)
        course.available_seats -= 1

        self.payments.append({
            "student": student.name,
            "amount_cents": amount_cents
        })
        self.reservations.append(student.name)

        return ReservationResult("CONFIRMED", student.name, amount_cents)
