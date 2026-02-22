from models import Student, Classroom
from analytics import top_performing_student, lowest_performing_student, ranking_students, grade_distribution
from utils import load_students_from_csv, save_students_to_csv, get_valid_input, validate_name, validate_student_id, validate_grade
import os

def main():
    classroom = Classroom()
    data_file = os.path.join(os.path.dirname(__file__), '..', 'data.csv')

    while True:
        print("\nStudent Performance Analyzer System")
        print("1. Load students from CSV")
        print("2. Add student")
        print("3. Remove student")
        print("4. Search student")
        print("5. Show analytics")
        print("6. Save to CSV")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == '1':
                students = load_students_from_csv(data_file)
                for s in students:
                    classroom.add_student(s)
                print("Loaded {} students.".format(len(students)))

            elif choice == '2':
                name = get_valid_input("Enter name: ", validate_name)
                student_id = int(get_valid_input("Enter student ID: ", validate_student_id))
                grade = float(get_valid_input("Enter grade: ", validate_grade))
                student = Student(name, student_id, [grade])
                classroom.add_student(student)
                print("Student added.")

            elif choice == '3':
                student_id = int(get_valid_input("Enter student ID to remove: ", validate_student_id))
                classroom.remove_student(student_id)
                print("Student removed.")

            elif choice == '4':
                student_id = int(get_valid_input("Enter student ID to search: ", validate_student_id))
                student = classroom.search_student(student_id)
                if student:
                    print(student)
                else:
                    print("Student not found.")

            elif choice == '5':
                if not classroom.students:
                    print("No students in classroom.")
                    continue
                top = top_performing_student(classroom)
                low = lowest_performing_student(classroom)
                ranking = ranking_students(classroom)
                dist = grade_distribution(classroom)
                print("Classroom average: {:.2f}".format(classroom.calculate_classroom_average()))
                print("Top student: {}".format(top))
                print("Lowest student: {}".format(low))
                print("Ranking:")
                for i, s in enumerate(ranking, 1):
                    print("{}. {}".format(i, s))
                print("Grade distribution:")
                for cat, count in dist.items():
                    print("{}: {}".format(cat, count))

            elif choice == '6':
                save_students_to_csv(data_file, classroom)
                print("Saved to CSV.")

            elif choice == '7':
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Error: {}".format(e))

if __name__ == "__main__":
    main()