import unittest
from models import Student, Course
from payment import Card, Voucher
from reservation_service import ReservationService

class TestLSP(unittest.TestCase):
    def test_card_accepts_positive_amount(self):
        self.assertTrue(Card().pay(9000))

    def test_voucher_accepts_positive_amount(self):
        self.assertTrue(Voucher().pay(9000))

    def test_card_rejects_zero_and_negative(self):
        for amount in (0, -1):
            with self.assertRaises(ValueError):
                Card().pay(amount)

    def test_voucher_rejects_zero_and_negative(self):
        for amount in (0, -1):
            with self.assertRaises(ValueError):
                Voucher().pay(amount)

    def test_last_seat_reservation(self):
        service = ReservationService()
        course = Course("Java Advanced", 1)
        result1 = service.reserve(Student("Student1"), course, Card(), 9000)
        result2 = service.reserve(Student("Student2"), course, Card(), 9000)

        self.assertEqual(result1.status, "CONFIRMED")
        self.assertEqual(result2.status, "FULL")
        self.assertEqual(course.available_seats, 0)

    def test_scholarship_voucher_reservation(self):
        service = ReservationService()
        course = Course("Java Advanced Scholarship", 1)
        result = service.reserve(Student("Student2"), course, Voucher(), 9000)

        self.assertEqual(result.status, "CONFIRMED")
        self.assertEqual(course.available_seats, 0)

    def test_smallest_positive_amount(self):
        self.assertTrue(Card().pay(1))
        self.assertTrue(Voucher().pay(1))

if __name__ == "__main__":
    unittest.main()
