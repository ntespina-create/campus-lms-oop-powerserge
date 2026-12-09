class StudentProfile:
    def __init__(self, student_name: str, student_id: str, max_points: int = 100) -> None:
        self.student_name = student_name
        self.student_id = student_id
        self.max_points = max_points
        self.__total_score = 0.0

    def add_points(self, points_earned: float) -> float:
        if points_earned < 0:
            raise ValueError("Cannot add negative points!")
            
        if self.__total_score + points_earned > self.max_points:
            raise ValueError("Total score exceeds maximum allowed")
            
        self.__total_score += points_earned
        return self.__total_score

    def get_current_score(self) -> float:
        return self.__total_score
    def __init__(self, student_name, student_id, max_points=100):
        self.student_name = student_name
        self.student_id = student_id
        self.max_points = max_points
        self.__total_score = 0

    def add_points(self, points_earned):
        self.__total_score += points_earned
        if self.__total_score < 0:
            raise ValueError("Total score is invalid")
        elif self.__total_score > self.max_points:
            raise ValueError("Total score exceeds maximum allowed")
        else:
            return self.__total_score

    def get_current_score(self):
        return self.__total_score
        pass
    
