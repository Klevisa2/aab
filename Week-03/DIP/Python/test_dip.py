import unittest
from models import Student, Course
from payment import AcceptingPaymentProvider, DecliningPaymentProvider
from reservation_service import ReservationService

class TestDIP(unittest.TestCase):

    def test_student1_reserves_last_seat(self):
        service = ReservationService(AcceptingPaymentProvider())
        course = Course("Java Advanced", 1)

        result = service.reserve(Student("Student1"), course, 9000)

        self.assertEqual(result.status, "CONFIRMED")
        self.assertEqual(result.amount_cents, 9000)
        self.assertEqual(course.available_seats, 0)
        self.assertEqual(len(service.payments), 1)
        self.assertEqual(len(service.notifications), 1)

    def test_student2_gets_full(self):
        service = ReservationService(AcceptingPaymentProvider())
        course = Course("Java Advanced", 1)

        service.reserve(Student("Student1"), course, 9000)
        result = service.reserve(Student("Student2"), course, 9000)

        self.assertEqual(result.status, "FULL")
        self.assertEqual(len(service.payments), 1)

    def test_valid_payment_can_be_declined(self):
        service = ReservationService(DecliningPaymentProvider())
        course = Course("Java Advanced", 1)

        result = service.reserve(Student("Student1"), course, 9000)

        self.assertEqual(result.status, "PAYMENT_DECLINED")
        self.assertEqual(course.available_seats, 1)
        self.assertEqual(len(service.payments), 0)
        self.assertEqual(len(service.notifications), 0)

    def test_zero_payment_is_rejected(self):
        service = ReservationService(AcceptingPaymentProvider())
        course = Course("Java Advanced", 1)

        with self.assertRaises(ValueError):
            service.reserve(Student("Student1"), course, 0)

        self.assertEqual(course.available_seats, 1)

if __name__ == "__main__":
    unittest.main()
