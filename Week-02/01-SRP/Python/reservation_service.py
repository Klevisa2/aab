from models import (
    Reservation,
    Payment,
    ReservationStatus
)


class ReservationService:

    def __init__(
        self,
        pricing_service,
        reservation_repository,
        payment_repository,
        notification_service
    ):
        self.pricing_service = pricing_service
        self.reservation_repository = reservation_repository
        self.payment_repository = payment_repository
        self.notification_service = notification_service

    def reserve(self, student, course):

        if course.available_seats <= 0:
            reservation = Reservation(
                student.student_id,
                course.name,
                ReservationStatus.FULL,
                0
            )

            self.reservation_repository.save(reservation)
            return reservation

        amount = self.pricing_service.calculate_price(
            course.price_cents,
            student.plan
        )

        reservation = Reservation(
            student.student_id,
            course.name,
            ReservationStatus.CONFIRMED,
            amount
        )

        course.available_seats -= 1

        self.reservation_repository.save(reservation)

        payment = Payment(
            student.student_id,
            amount
        )

        self.payment_repository.save(payment)

        self.notification_service.send_confirmation(
            student.student_id,
            course.name
        )

        return reservation