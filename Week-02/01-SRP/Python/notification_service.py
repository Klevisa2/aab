from models import Notification


class NotificationService:

    def __init__(self):
        self.notifications = []

    def send_confirmation(self, student_id: str, course_name: str):
        notification = Notification(
            student_id,
            f"Reservation confirmed for {course_name}"
        )

        self.notifications.append(notification)