import unittest

from models import Course, Student
from pricing_service import PricingService
from reservation_service import ReservationService


class ReservationTests(unittest.TestCase):

    def setUp(self):
        self.pricing = PricingService()
        self.service = ReservationService(self.pricing)

    def test_student_reserves_and_second_student_finds_course_full(self):
        course = Course("Java Advanced", 10000, 1)

        student1 = Student("Ana", "Student1", "STUDENT")
        student2 = Student("Beni", "Student2", "STANDARD")

        result1 = self.service.reserve(student1, course)
        result2 = self.service.reserve(student2, course)

        self.assertEqual(result1.status, "CONFIRMED")
        self.assertEqual(result1.amount_cents, 9000)

        self.assertEqual(result2.status, "FULL")
        self.assertEqual(result2.amount_cents, 0)

        self.assertEqual(course.available_seats, 0)
        self.assertEqual(len(self.service.payments), 1)
        self.assertEqual(len(self.service.notifications), 1)

    def test_staff_reservation(self):
        course = Course("Java Advanced", 10000, 1)
        staff = Student("Arta", "Staff1", "STAFF")

        result = self.service.reserve(staff, course)

        self.assertEqual(result.status, "CONFIRMED")
        self.assertEqual(result.amount_cents, 7500)

        self.assertEqual(len(self.service.payments), 1)
        self.assertEqual(self.service.payments[0].amount_cents, 7500)

        self.assertEqual(len(self.service.notifications), 1)

    def test_course_initially_full(self):
        course = Course("Java Advanced", 10000, 0)
        student = Student("Ana", "Student1", "STUDENT")

        result = self.service.reserve(student, course)

        self.assertEqual(result.status, "FULL")
        self.assertEqual(result.amount_cents, 0)
        self.assertEqual(len(self.service.payments), 0)
        self.assertEqual(len(self.service.notifications), 0)


if __name__ == "__main__":
    unittest.main()