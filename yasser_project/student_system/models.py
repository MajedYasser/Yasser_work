class Student:
    def __init__(self, name, student_id, grades=None):
        self._name = name
        self._student_id = student_id
        self._grades = grades if grades else []

    @property
    def name(self):
        return self._name

    @property
    def student_id(self):
        return self._student_id

    @property
    def grades(self):
        return self._grades

    def add_grade(self, grade):
        self._grades.append(grade)

    def calculate_average(self):
        if not self._grades:
            return 0.0
        return sum(self._grades) / len(self._grades)

    def determine_grade_category(self):
        avg = self.calculate_average()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    @classmethod
    def from_dict(cls, data):
        return cls(data['name'], data['student_id'], data.get('grades', []))

    def to_dict(self):
        return {
            'name': self._name,
            'student_id': self._student_id,
            'grades': self._grades
        }

    def __str__(self):
        return "Student(ID: {}, Name: {}, Avg: {:.2f}, Category: {})".format(self._student_id, self._name, self.calculate_average(), self.determine_grade_category())


class Classroom:
    def __init__(self, students=None):
        self._students = students if students else []

    @property
    def students(self):
        return self._students

    def add_student(self, student):
        if not isinstance(student, Student):
            raise ValueError("Must be a Student instance")
        self._students.append(student)

    def remove_student(self, student_id):
        self._students = [s for s in self._students if s.student_id != student_id]

    def search_student(self, student_id):
        for student in self._students:
            if student.student_id == student_id:
                return student
        return None

    def calculate_classroom_average(self):
        if not self._students:
            return 0.0
        total = sum(s.calculate_average() for s in self._students)
        return total / len(self._students)

    @staticmethod
    def sort_students_by_average(students):
        return sorted(students, key=lambda s: s.calculate_average(), reverse=True)

    def __str__(self):
        return "Classroom with {} students".format(len(self._students))