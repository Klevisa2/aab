import unittest

from models import Course, Student, Plan, ReservationStatus
from pricing_service import PricingService
from repositories import ReservationRepository, PaymentRepository
from notification_service import NotificationService
from reservation_service import ReservationService


class ReservationTests(unittest.TestCase):

    def setUp(self):
        self.pricing = PricingService()
        self.reservations = ReservationRepository()
        self.payments = PaymentRepository()
        self.notifications = NotificationService()

        self.service = ReservationService(
            self.pricing,
            self.reservations,
            self.payments,
            self.notifications
        )

    def test_student_reserves_and_second_student_finds_course_full(self):
        course = Course("Java Advanced", 10000, 1)

        student1 = Student("Ana", "Student1", Plan.STUDENT)
        student2 = Student("Beni", "Student2", Plan.STANDARD)

        result1 = self.service.reserve(student1, course)
        result2 = self.service.reserve(student2, course)

        self.assertEqual(result1.status, ReservationStatus.CONFIRMED)
        self.assertEqual(result1.amount_cents, 9000)

        self.assertEqual(result2.status, ReservationStatus.FULL)
        self.assertEqual(result2.amount_cents, 0)

        self.assertEqual(course.available_seats, 0)
        self.assertEqual(len(self.payments.payments), 1)
        self.assertEqual(len(self.notifications.notifications), 1)

    def test_course_initially_full(self):
        course = Course("Java Advanced", 10000, 0)
        student = Student("Ana", "Student1", Plan.STUDENT)

        result = self.service.reserve(student, course)

        self.assertEqual(result.status, ReservationStatus.FULL)
        self.assertEqual(result.amount_cents, 0)
        self.assertEqual(len(self.payments.payments), 0)
        self.assertEqual(len(self.notifications.notifications), 0)

    def test_standard_student_reserves_first(self):
        course = Course("Java Advanced", 10000, 1)
        student = Student("Beni", "Student2", Plan.STANDARD)

        result = self.service.reserve(student, course)

        self.assertEqual(result.status, ReservationStatus.CONFIRMED)
        self.assertEqual(result.amount_cents, 10000)
        self.assertEqual(course.available_seats, 0)
        self.assertEqual(len(self.payments.payments), 1)


if __name__ == "__main__":
    unittest.main()