import unittest

from pricing_service import PricingService


class PricingTests(unittest.TestCase):

    def setUp(self):
        self.pricing = PricingService()

    def test_standard_price(self):
        self.assertEqual(
            self.pricing.calculate_price(10000, "STANDARD"),
            10000
        )

    def test_student_discount(self):
        self.assertEqual(
            self.pricing.calculate_price(10000, "STUDENT"),
            9000
        )

    def test_professor_discount(self):
        self.assertEqual(
            self.pricing.calculate_price(10000, "PROFESSOR"),
            8000
        )

    def test_alumni_discount(self):
        self.assertEqual(
            self.pricing.calculate_price(10000, "ALUMNI"),
            8500
        )

    def test_staff_discount(self):
        self.assertEqual(
            self.pricing.calculate_price(10000, "STAFF"),
            7500
        )

    def test_staff_discount_with_fractional_result(self):
        self.assertEqual(
            self.pricing.calculate_price(12345, "STAFF"),
            9258
        )

    def test_unknown_plan_has_no_discount(self):
        self.assertEqual(
            self.pricing.calculate_price(10000, "UNKNOWN"),
            10000
        )

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            self.pricing.calculate_price(-100, "STAFF")


if __name__ == "__main__":
    unittest.main()