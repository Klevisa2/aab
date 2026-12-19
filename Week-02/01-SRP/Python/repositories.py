from models import Reservation, Payment


class ReservationRepository:

    def __init__(self):
        self.reservations = []

    def save(self, reservation: Reservation):
        self.reservations.append(reservation)


class PaymentRepository:

    def __init__(self):
        self.payments = []

    def save(self, payment: Payment):
        self.payments.append(payment)