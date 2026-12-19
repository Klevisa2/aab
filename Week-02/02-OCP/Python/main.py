from models import Course, Student
from pricing_service import PricingService
from reservation_service import ReservationService


course = Course("Java Advanced", 10000, 1)

student1 = Student("Ana", "Student1", "STUDENT")
student2 = Student("Beni", "Student2", "STANDARD")

pricing = PricingService()
service = ReservationService(pricing)

result1 = service.reserve(student1, course)
result2 = service.reserve(student2, course)

print("First reservation:", result1.status)
print("First payment:", result1.amount_cents, "cents")

print("Second reservation:", result2.status)
print("Second payment:", result2.amount_cents, "cents")

print("Remaining seats:", course.available_seats)
print("Total payments:", len(service.payments))
print("Total notifications:", len(service.notifications))