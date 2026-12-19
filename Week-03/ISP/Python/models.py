from dataclasses import dataclass
from interfaces import StudentView, AdminView

@dataclass
class Student:
    name: str

@dataclass
class Course:
    name: str
    available_seats: int

@dataclass
class ReservationResult:
    status: str
    student: str
    amount_cents: int

class StudentOnly(StudentView):
    def __init__(self, name: str):
        self.name = name

    def get_test_result(self) -> str:
        return "TEST"

class StudentWithAdminAccess(StudentOnly, AdminView):
    def get_admin_details(self) -> str:
        return f"Administrative details for {self.name}"
