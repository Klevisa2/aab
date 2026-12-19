from models import (
    Reservation,
    Payment,
    Notification
)


class ReservationService:

    def __init__(self, pricing_service):
        self.pricing_service = pricing_service
        self.reservations = []
        self.payments = []
        self.notifications = []

    def reserve(self, student, course):

        if course.available_seats <= 0:
            reservation = Reservation(
                student.student_id,
                course.name,
                "FULL",
                0
            )

            self.reservations.append(reservation)
            return reservation

        amount = self.pricing_service.calculate_price(
            course.price_cents,
            student.plan
        )

        reservation = Reservation(
            student.student_id,
            course.name,
            "CONFIRMED",
            amount
        )

        course.available_seats -= 1
        self.reservations.append(reservation)

        payment = Payment(
            student.student_id,
            amount
        )

        self.payments.append(payment)

        notification = Notification(
            student.student_id,
            f"Reservation confirmed for {course.name}"
        )

        self.notifications.append(notification)

        return reservation