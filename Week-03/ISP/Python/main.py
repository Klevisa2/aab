from models import Student, Course, StudentOnly, StudentWithAdminAccess
from payment import PaymentProvider
from reservation_service import ReservationService
from screens import StudentScreen, AdminScreen

student1 = Student("Student1")
student2 = Student("Student2")
course = Course("Java Advanced", 1)

service = ReservationService(PaymentProvider())

result1 = service.reserve(student1, course, 9000)
result2 = service.reserve(student2, course, 9000)

print("RESERVATIONS")
print(result1)
print(result2)

print("\nPAYMENTS")
print(service.payments)

print("\nNOTIFICATIONS")
print(service.notifications)

student = StudentOnly("Student1")

print("\nSTUDENT SCREEN")
print(StudentScreen().display(student))

print("\nADMIN SCREEN WITH StudentOnly")
try:
    print(AdminScreen().display(student))
except TypeError as error:
    print("Expected exception:", error)

admin_student = StudentWithAdminAccess("Student1")

print("\nADMIN SCREEN WITH ADMIN ACCESS")
print(AdminScreen().display(admin_student))
