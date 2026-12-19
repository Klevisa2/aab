from interfaces import StudentView, AdminView

class StudentScreen:
    def display(self, student: StudentView) -> str:
        return student.get_test_result()

class AdminScreen:
    def display(self, student: AdminView) -> str:
        if not isinstance(student, AdminView):
            raise TypeError("AdminScreen requires an AdminView object")
        return student.get_admin_details()
