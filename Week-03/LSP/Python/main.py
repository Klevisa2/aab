from models import Student, Course
from payment import Card, Voucher
from reservation_service import ReservationService

student1 = Student("Student1")
student2 = Student("Student2")

course = Course("Java Advanced", 1)
service = ReservationService()

result1 = service.reserve(student1, course, Card(), 9000)
result2 = service.reserve(student2, course, Card(), 9000)

print("CARD RESERVATION")
print(result1)
print(result2)

scholarship_course = Course("Java Advanced Scholarship", 1)
result3 = service.reserve(student2, scholarship_course, Voucher(), 9000)

print("\nVOUCHER RESERVATION")
print(result3)

print("\nPAYMENTS")
print(service.payments)
