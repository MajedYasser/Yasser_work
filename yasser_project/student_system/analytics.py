from models import Classroom

def top_performing_student(classroom):
    if not classroom.students:
        return None
    return max(classroom.students, key=lambda s: s.calculate_average())

def lowest_performing_student(classroom):
    if not classroom.students:
        return None
    return min(classroom.students, key=lambda s: s.calculate_average())

def ranking_students(classroom):
    return Classroom.sort_students_by_average(classroom.students)

def grade_distribution(classroom):
    distribution = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for student in classroom.students:
        category = student.determine_grade_category()
        distribution[category] += 1
    return distribution