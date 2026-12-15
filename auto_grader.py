class BatchGrader:
    def process_grades(self, assignment_list: list, student_profile) -> None:
        print("--- Running Auto-Grader for", student_profile.student_name, "---")
        for task in assignment_list:
            task.get_details()
            score = task.grade_work()
            student_profile.add_points(score)
        print("\nFinal Grade Processed! Total Score:", student_profile.get_current_score())
