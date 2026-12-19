from abc import ABC, abstractmethod

class StudentView(ABC):
    @abstractmethod
    def get_test_result(self) -> str:
        pass

class AdminView(ABC):
    @abstractmethod
    def get_admin_details(self) -> str:
        pass
