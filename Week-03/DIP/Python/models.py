from dataclasses import dataclass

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
