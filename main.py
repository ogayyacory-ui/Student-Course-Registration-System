from services.school_system import SchoolSystem
from model.student import student
from model.course import course


def print_menu():
    print(" Student Course Registration System ")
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
    print()
    print("0. Exit")
    print()


def main():
    system = SchoolSystem()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_id = input("Enter student ID: ").strip()
            email = input("Enter student email: ").strip()
            phone_number = input("Enter student phone number: ").strip()
            system.add_student(student(student_id, email, phone_number))
            print("Student added successfully!")

        elif choice == "2":
            students = system.get_students()
            if not students:
                print("No students found.")
            else:
                for info in students:
                    print(info)

        elif choice == "3":
            student_id = input("Enter student ID to search: ").strip()
            found = system.find_student_by_id(student_id)
            if found:
                print(found.get_info())
            else:
                print("Student not found.")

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
            system.add_course(course(course_id, course_name, trainer_name, capacity))
            print("Course added successfully!")

        elif choice == "5":
            courses = system.get_courses()
            if not courses:
                print("No courses found.")
            else:
                for info in courses:
                    print(info)

        elif choice == "6":
            student_id = input("Enter student ID: ").strip()
            course_id = input("Enter course ID: ").strip()
            message = system.register_student_to_course(student_id, course_id)
            print(message)

        elif choice == "7":
            course_id = input("Enter course ID: ").strip()
            students = system.get_students_in_course(course_id)
            if not students:
                print("No students found for this course.")
            else:
                for student_info in students:
                    print(student_info)

        elif choice == "8":
            student_id = input("Enter student ID: ").strip()
            courses = system.get_courses_for_student(student_id)
            if not courses:
                print("No courses found for this student.")
            else:
                for course_info in courses:
                    print(course_info)

        elif choice == "9":
            system.save_data()
            print("Data saved successfully.")

        elif choice == "10":
            system.load_data()
            print("Data loaded successfully.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose a valid number.")


if __name__ == "__main__":
    main()