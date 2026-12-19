from dataclasses import dataclass


@dataclass
class Course:
    name: str
    price_cents: int
    available_seats: int


@dataclass
class Student:
    name: str
    student_id: str
    plan: str


@dataclass
class Reservation:
    student_id: str
    course_name: str
    status: str
    amount_cents: int


@dataclass
class Payment:
    student_id: str
    amount_cents: int


@dataclass
class Notification:
    student_id: str
    message: str