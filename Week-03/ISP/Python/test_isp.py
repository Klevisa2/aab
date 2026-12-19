import unittest
from models import Student, Course, StudentOnly, StudentWithAdminAccess
from payment import PaymentProvider
from reservation_service import ReservationService
from screens import StudentScreen, AdminScreen

class TestISP(unittest.TestCase):

    def test_student1_reserves_last_seat(self):
        service = ReservationService(PaymentProvider())
        course = Course("Java Advanced", 1)
        result = service.reserve(Student("Student1"), course, 9000)
        self.assertEqual(result.status, "CONFIRMED")
        self.assertEqual(result.amount_cents, 9000)
        self.assertEqual(course.available_seats, 0)

    def test_student2_gets_full(self):
        service = ReservationService(PaymentProvider())
        course = Course("Java Advanced", 1)
        service.reserve(Student("Student1"), course, 9000)
        result = service.reserve(Student("Student2"), course, 9000)
        self.assertEqual(result.status, "FULL")
        self.assertEqual(len(service.payments), 1)

    def test_payment_and_notification_are_recorded(self):
        service = ReservationService(PaymentProvider())
        course = Course("Java Advanced", 1)
        service.reserve(Student("Student1"), course, 9000)
        self.assertEqual(len(service.payments), 1)
        self.assertEqual(len(service.notifications), 1)

    def test_student_screen_returns_test(self):
        student = StudentOnly("Student1")
        self.assertEqual(StudentScreen().display(student), "TEST")

    def test_student_only_does_not_have_admin_access(self):
        student = StudentOnly("Student1")
        with self.assertRaises(TypeError):
            AdminScreen().display(student)

    def test_admin_student_can_access_admin_screen(self):
        student = StudentWithAdminAccess("Student1")
        self.assertEqual(
            AdminScreen().display(student),
            "Administrative details for Student1"
        )

    def test_student_only_has_no_admin_method(self):
        student = StudentOnly("Student1")
        self.assertFalse(hasattr(student, "get_admin_details"))

if __name__ == "__main__":
    unittest.main()
