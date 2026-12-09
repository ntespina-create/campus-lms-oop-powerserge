from abc import ABC, abstractmethod


class AcademicTask(ABC):
    def __init__(self, title: str, max_points: int) -> None:
        self.title = title
        self.max_points = max_points
        self.is_graded = False

    @abstractmethod
    def submit_work(self) -> None:
        pass

    @abstractmethod
    def grade_work(self) -> float:
        pass

    @abstractmethod
    def get_details(self) -> None:
        pass
