import csv
import os

def load_students_from_csv(file_path):
    students = []
    if not os.path.exists(file_path):
        return students
    try:
        with open(file_path, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                student_id = int(row['StudentID'])
                name = row['Name']
                grades_str = row['Grades']
                grades = [float(g.strip()) for g in grades_str.split(',')]
                student = Student(name, student_id, grades)
                students.append(student)
    except Exception as e:
        print("Error loading CSV: {}".format(e))
    return students

def save_students_to_csv(file_path, classroom):
    try:
        with open(file_path, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['StudentID', 'Name', 'Grades'])
            for student in classroom.students:
                avg = student.calculate_average()
                writer.writerow([student.student_id, student.name, "{:.2f}".format(avg)])
    except Exception as e:
        print("Error saving CSV: {}".format(e))

def validate_name(name):
    return isinstance(name, str) and len(name.strip()) > 0

def validate_student_id(student_id):
    try:
        return int(student_id) > 0
    except:
        return False

def validate_grade(grade):
    try:
        g = float(grade)
        return 0 <= g <= 100
    except:
        return False

def get_valid_input(prompt, validator):
    while True:
        value = input(prompt).strip()
        if validator(value):
            return value
        print("Invalid input, try again.")

# Import Student here to avoid circular import
from models import Student