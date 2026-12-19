from models import Course, Student, Plan
from pricing_service import PricingService
from repositories import ReservationRepository, PaymentRepository
from notification_service import NotificationService
from reservation_service import ReservationService


course = Course("Java Advanced", 10000, 1)

student1 = Student("Ana", "Student1", Plan.STUDENT)
student2 = Student("Beni", "Student2", Plan.STANDARD)

pricing = PricingService()
reservations = ReservationRepository()
payments = PaymentRepository()
notifications = NotificationService()

service = ReservationService(
    pricing,
    reservations,
    payments,
    notifications
)

result1 = service.reserve(student1, course)
result2 = service.reserve(student2, course)

print("First reservation:", result1.status.value)
print("First payment:", result1.amount_cents, "cents")

print("Second reservation:", result2.status.value)
print("Second payment:", result2.amount_cents, "cents")

print("Remaining seats:", course.available_seats)
print("Total payments:", len(payments.payments))
print("Total notifications:", len(notifications.notifications))