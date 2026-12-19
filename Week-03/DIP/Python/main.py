from models import Student, Course
from payment import AcceptingPaymentProvider, DecliningPaymentProvider
from reservation_service import ReservationService

student1 = Student("Student1")
student2 = Student("Student2")

course = Course("Java Advanced", 1)
service = ReservationService(AcceptingPaymentProvider())

result1 = service.reserve(student1, course, 9000)
result2 = service.reserve(student2, course, 9000)

print("NORMAL RESERVATION")
print(result1)
print(result2)
print("Payments:", service.payments)
print("Notifications:", service.notifications)

declined_course = Course("Java Advanced - Declined Payment", 1)
declined_service = ReservationService(DecliningPaymentProvider())

declined_result = declined_service.reserve(student2, declined_course, 9000)

print("\nDECLINED PAYMENT")
print(declined_result)
print("Remaining seats:", declined_course.available_seats)
print("Payments:", declined_service.payments)
