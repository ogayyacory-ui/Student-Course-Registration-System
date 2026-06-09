
import json
import os

from services.school_system import SchoolSystem
from model.student import Student
from model.course import Course

CONFIG_FILENAME = "config.json"
DEFAULT_ADMIN_CREDENTIALS = {
    "username": "admin",
    "password": "admin123"
}


def load_admin_credentials():
    script_dir = os.path.abspath(os.path.dirname(__file__))
    config_path = os.path.join(script_dir, CONFIG_FILENAME)

    if not os.path.exists(config_path):
        with open(config_path, "w", encoding="utf-8") as config_file:
            json.dump(DEFAULT_ADMIN_CREDENTIALS, config_file, indent=2)
        return DEFAULT_ADMIN_CREDENTIALS.copy()

    try:
        with open(config_path, "r", encoding="utf-8") as config_file:
            credentials = json.load(config_file)
        if (
            isinstance(credentials, dict)
            and "username" in credentials
            and "password" in credentials
        ):
            return {
                "username": str(credentials["username"]),
                "password": str(credentials["password"]),
            }
    except (json.JSONDecodeError, OSError):
        pass

    with open(config_path, "w", encoding="utf-8") as config_file:
        json.dump(DEFAULT_ADMIN_CREDENTIALS, config_file, indent=2)
    return DEFAULT_ADMIN_CREDENTIALS.copy()


ADMIN_CREDENTIALS = load_admin_credentials()


def print_menu():
    print("===== Student Course Registration System =====")
    print()
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Add Course")
    print("5. View Courses")
    print("6. Register Student to Course")
    print("7. View Students in a Course")
    print("8. View Courses for a Student")
    print("9. Save Data")
    print("10. Load Data")
    print("11. Delete Student")
    print("12. Delete Course")
    print("13. Update Student")
    print("14. Update Course")
    print("15. Show Available Slots")
    print("16. Export Report")
    print("17. Sort Students Alphabetically")
    print("18. Sort Courses by Available Slots")
    print()
    print("0. Exit")
    print()


def print_divider():
    print("-" * 40)


def admin_login():
    print("===== Admin Login =====")
    for attempt in range(3):
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        if (
            username == ADMIN_CREDENTIALS["username"]
            and password == ADMIN_CREDENTIALS["password"]
        ):
            print("Login successful. Welcome, admin!\n")
            return True
        print("Invalid credentials. Please try again.\n")
    print("Too many failed login attempts. Exiting.")
    return False


def main():
    if not admin_login():
        return

    system = SchoolSystem()
    print("Loaded saved data.")

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = input("Enter student ID: ").strip()
            name = input("Enter student name: ").strip()
            email = input("Enter student email: ").strip()
            phone_number = input("Enter student phone number: ").strip()
            message = system.add_student(Student(student_id, name, email, phone_number))
            print(message)

        elif choice == "2":
            students = system.get_students()
            if not students:
                print("No students found.")
            else:
                for info in students:
                    print(info)
                    print_divider()

        elif choice == "3":
            query = input("Enter student ID or name to search: ").strip()
            found_students = system.search_students(query)
            if not found_students:
                print("Student not found.")
            else:
                for student in found_students:
                    print(student.get_info())
                    print_divider()

        elif choice == "4":
            course_id = input("Enter course ID: ").strip()
            course_name = input("Enter course name: ").strip()
            trainer_name = input("Enter trainer name: ").strip()
            capacity_input = input("Enter course capacity: ").strip()
            try:
                capacity = int(capacity_input)
            except ValueError:
                print("Invalid capacity. Please enter a number.")
                continue
            message = system.add_course(Course(course_id, course_name, trainer_name, capacity))
            print(message)

        elif choice == "5":
            courses = system.get_courses()
            if not courses:
                print("No courses found.")
            else:
                for info in courses:
                    print(info)
                    print_divider()

        elif choice == "6":
            student_id = input("Enter student ID: ").strip()
            course_id = input("Enter course ID: ").strip()
            message = system.register_student_to_course(student_id, course_id)
            print(message)

        elif choice == "7":
            course_id = input("Enter course ID: ").strip()
            course = system.find_course_by_id(course_id)
            if not course:
                print("Course not found.")
                continue
            students = system.get_students_in_course(course_id)
            if not students:
                print("No students found for this course.")
            else:
                print(f"Students registered in {course.course_name}:")
                for student_info in students:
                    print(student_info)
                    print_divider()

        elif choice == "8":
            student_id = input("Enter student ID: ").strip()
            student = system.find_student_by_id(student_id)
            if not student:
                print("Student not found.")
                continue
            courses = system.get_courses_for_student(student_id)
            if not courses:
                print("No courses found for this student.")
            else:
                print(f"Courses registered by {student.name}:")
                for course_info in courses:
                    print(course_info)
                    print_divider()

        elif choice == "9":
            system.save_data()
            print("Data saved successfully.")

        elif choice == "10":
            system.load_data()
            print("Data loaded successfully.")

        elif choice == "11":
            student_id = input("Enter student ID to delete: ").strip()
            print(system.delete_student(student_id))

        elif choice == "12":
            course_id = input("Enter course ID to delete: ").strip()
            print(system.delete_course(course_id))

        elif choice == "13":
            student_id = input("Enter student ID to update: ").strip()
            name = input("Enter new name: ").strip()
            email = input("Enter new email: ").strip()
            phone_number = input("Enter new phone number: ").strip()
            print(system.update_student(student_id, name, email, phone_number))

        elif choice == "14":
            course_id = input("Enter course ID to update: ").strip()
            course_name = input("Enter new course name: ").strip()
            trainer_name = input("Enter new trainer name: ").strip()
            capacity_input = input("Enter new course capacity: ").strip()
            try:
                capacity = int(capacity_input)
            except ValueError:
                print("Invalid capacity. Please enter a number.")
                continue
            print(system.update_course(course_id, course_name, trainer_name, capacity))

        elif choice == "15":
            course_id = input("Enter course ID: ").strip()
            available = system.get_available_slots(course_id)
            if available is None:
                print("Course not found.")
            else:
                print(f"Available slots for course {course_id}: {available}")

        elif choice == "16":
            print(system.export_report())

        elif choice == "17":
            students = system.get_students_sorted()
            if not students:
                print("No students found.")
            else:
                for info in students:
                    print(info)
                    print_divider()

        elif choice == "18":
            courses = system.get_courses_sorted_by_available_slots()
            if not courses:
                print("No courses found.")
            else:
                for info in courses:
                    print(info)
                    print_divider()

        elif choice == "0":
            system.save_data()
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a valid number.")


if __name__ == "__main__":
    main()
