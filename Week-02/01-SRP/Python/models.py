from dataclasses import dataclass
from enum import Enum


class Plan(Enum):
    STANDARD = "STANDARD"
    STUDENT = "STUDENT"


class ReservationStatus(Enum):
    CONFIRMED = "CONFIRMED"
    FULL = "FULL"


@dataclass
class Course:
    name: str
    price_cents: int
    available_seats: int


@dataclass
class Student:
    name: str
    student_id: str
    plan: Plan


@dataclass
class Reservation:
    student_id: str
    course_name: str
    status: ReservationStatus
    amount_cents: int


@dataclass
class Payment:
    student_id: str
    amount_cents: int


@dataclass
class Notification:
    student_id: str
    message: str