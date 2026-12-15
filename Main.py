from student import StudentProfile
from portal import CoursePortal
from quiz_task import Quiz
from essay_task import Essay
from auto_grader import BatchGrader


def main() -> None:
    student = StudentProfile("Juan Dela Cruz", "2026-001", max_points=400)
    portal = CoursePortal("CS 4 - Object-Oriented Programming")

    portal.accept_submission(student.student_name)
    print()

    quiz1 = Quiz("Midterm OOP Quiz", 100, 10)
    quiz1.submit_work(9)

    quiz2 = Quiz("Polymorphism Pop Quiz", 50, 5)
    quiz2.submit_work(5)

    essay1 = Essay("Abstraction Reflection", 100, 500)
    essay1.submit_work(620)

    essay2 = Essay("Inheritance Case Study", 100, 500)
    essay2.submit_work(350)
    print()

    finals_queue = [quiz1, essay1, quiz2, essay2]
    grader = BatchGrader()
    grader.process_grades(finals_queue, student)


if _name_ == "_main_":
    main()
