import json
import os
from datetime import datetime

from model.student import Student
from model.course import Course


class SchoolSystem:
    def __init__(self):
        self.students = []
        self.courses = []
        self.registrations = []
        self.data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
        self.students_file = os.path.join(self.data_dir, "students.json")
        self.courses_file = os.path.join(self.data_dir, "courses.json")
        self.registrations_file = os.path.join(self.data_dir, "registrations.json")
        self.reports_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "reports"))
        self.load_data()

    def validate_student(self, student):
        if not student.student_id:
            return "Student ID cannot be empty."
        if not student.name:
            return "Student name cannot be empty."
        if not student.email or "@" not in student.email:
            return "Invalid email address."
        if not student.phone_number:
            return "Phone number cannot be empty."
        if self.find_student_by_id(student.student_id):
            return "A student with this ID already exists."
        return None

    def validate_course(self, course):
        if not course.course_id:
            return "Course ID cannot be empty."
        if not course.course_name:
            return "Course name cannot be empty."
        if not course.trainer_name:
            return "Trainer name cannot be empty."
        if not isinstance(course.capacity, int) or course.capacity <= 0:
            return "Course capacity must be a positive number."
        if self.find_course_by_id(course.course_id):
            return "A course with this ID already exists."
        return None

    def add_student(self, student):
        error = self.validate_student(student)
        if error:
            return error
        self.students.append(student)
        return f"Student {student.name} added successfully."

    def add_course(self, course):
        error = self.validate_course(course)
        if error:
            return error
        self.courses.append(course)
        return f"Course {course.course_name} added successfully."

    def get_students(self):
        return [student.get_info() for student in self.students]

    def get_students_sorted(self):
        return [student.get_info() for student in sorted(self.students, key=lambda student: student.name.lower())]

    def get_courses(self):
        return [course.get_info() for course in self.courses]

    def get_courses_sorted_by_available_slots(self):
        sorted_courses = sorted(self.courses, key=lambda course: self.get_available_slots(course.course_id), reverse=True)
        return [course.get_info() + f"\nAvailable Slots: {self.get_available_slots(course.course_id)}" for course in sorted_courses]

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.student_id.lower() == student_id.lower():
                return student
        return None

    def find_course_by_id(self, course_id):
        for course in self.courses:
            if course.course_id.lower() == course_id.lower():
                return course
        return None

    def search_students(self, query):
        query_lower = query.lower().strip()
        return [student for student in self.students if student.student_id.lower() == query_lower or query_lower in student.name.lower()]

    def register_student_to_course(self, student_id, course_id):
        student = self.find_student_by_id(student_id)
        if not student:
            return "Student not found."

        course = self.find_course_by_id(course_id)
        if not course:
            return "Course not found."

        for registration in self.registrations:
            if registration["student_id"].lower() == student_id.lower() and registration["course_id"].lower() == course_id.lower():
                return f"{student.name} is already registered for this course."

        students_in_course = self.get_students_in_course(course_id)
        if len(students_in_course) >= course.capacity:
            return "Registration failed. This course is already full."

        self.registrations.append({
            "student_id": student.student_id,
            "course_id": course.course_id,
            "registered_at": datetime.now().isoformat(),
        })
        return f"{student.name} successfully registered for {course.course_name}."

    def get_students_in_course(self, course_id):
        results = []
        for reg in self.registrations:
            if reg["course_id"].lower() == course_id.lower():
                student = self.find_student_by_id(reg["student_id"])
                if student:
                    results.append(student.get_info() + f"\nRegistered At: {reg.get('registered_at', 'unknown')}")
        return results

    def get_courses_for_student(self, student_id):
        results = []
        for reg in self.registrations:
            if reg["student_id"].lower() == student_id.lower():
                course = self.find_course_by_id(reg["course_id"])
                if course:
                    results.append(course.get_info() + f"\nRegistered At: {reg.get('registered_at', 'unknown')}")
        return results

    def get_available_slots(self, course_id):
        course = self.find_course_by_id(course_id)
        if not course:
            return None
        registered_count = len([reg for reg in self.registrations if reg["course_id"].lower() == course_id.lower()])
        return max(course.capacity - registered_count, 0)

    def update_student(self, student_id, name, email, phone_number):
        student = self.find_student_by_id(student_id)
        if not student:
            return "Student not found."
        if not name:
            return "Student name cannot be empty."
        if not email or "@" not in email:
            return "Invalid email address."
        if not phone_number:
            return "Phone number cannot be empty."
        student.name = name.strip()
        student.email = email.strip()
        student.phone_number = phone_number.strip()
        return f"Student {student.student_id} updated successfully."

    def update_course(self, course_id, course_name, trainer_name, capacity):
        course = self.find_course_by_id(course_id)
        if not course:
            return "Course not found."
        if not course_name:
            return "Course name cannot be empty."
        if not trainer_name:
            return "Trainer name cannot be empty."
        if not isinstance(capacity, int) or capacity <= 0:
            return "Course capacity must be a positive number."
        registered_count = len([reg for reg in self.registrations if reg["course_id"].lower() == course_id.lower()])
        if capacity < registered_count:
            return "New capacity cannot be smaller than the number of registered students."
        course.course_name = course_name.strip()
        course.trainer_name = trainer_name.strip()
        course.capacity = capacity
        return f"Course {course.course_id} updated successfully."

    def delete_student(self, student_id):
        student = self.find_student_by_id(student_id)
        if not student:
            return "Student not found."
        self.students = [s for s in self.students if s.student_id.lower() != student_id.lower()]
        self.registrations = [reg for reg in self.registrations if reg["student_id"].lower() != student_id.lower()]
        return f"Student {student_id} deleted successfully."

    def delete_course(self, course_id):
        course = self.find_course_by_id(course_id)
        if not course:
            return "Course not found."
        self.courses = [c for c in self.courses if c.course_id.lower() != course_id.lower()]
        self.registrations = [reg for reg in self.registrations if reg["course_id"].lower() != course_id.lower()]
        return f"Course {course_id} deleted successfully."

    def export_report(self):
        os.makedirs(self.reports_dir, exist_ok=True)
        report_path = os.path.join(self.reports_dir, "registration_report.txt")
        with open(report_path, "w", encoding="utf-8") as report_file:
            report_file.write("Student Course Registration Report\n")
            report_file.write("=" * 40 + "\n\n")
            report_file.write("Students:\n")
            for student in self.students:
                report_file.write(student.get_info() + "\n\n")
            report_file.write("Courses:\n")
            for course in self.courses:
                report_file.write(course.get_info() + "\n\n")
            report_file.write("Registrations:\n")
            for reg in self.registrations:
                student = self.find_student_by_id(reg.get("student_id", ""))
                course = self.find_course_by_id(reg.get("course_id", ""))
                report_file.write(f"Student: {student.name if student else 'Unknown'} ({reg.get('student_id', '')})\n")
                report_file.write(f"Course: {course.course_name if course else 'Unknown'} ({reg.get('course_id', '')})\n")
                report_file.write(f"Registered At: {reg.get('registered_at', 'unknown')}\n\n")
        return f"Report exported to {report_path}."

    def save_data(self):
        os.makedirs(self.data_dir, exist_ok=True)

        with open(self.students_file, "w", encoding="utf-8") as f:
            json.dump([
                {
                    "student_id": student.student_id,
                    "name": student.name,
                    "email": student.email,
                    "phone_number": student.phone_number,
                }
                for student in self.students
            ], f, indent=2)

        with open(self.courses_file, "w", encoding="utf-8") as f:
            json.dump([
                {
                    "course_id": course.course_id,
                    "course_name": course.course_name,
                    "trainer_name": course.trainer_name,
                    "capacity": course.capacity,
                }
                for course in self.courses
            ], f, indent=2)

        with open(self.registrations_file, "w", encoding="utf-8") as f:
            json.dump(self.registrations, f, indent=2)

    def load_data(self):
        def load_json_file(path):
            if not os.path.exists(path):
                return []
            with open(path, "r", encoding="utf-8") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []

        self.students = []
        self.courses = []
        self.registrations = []

        for item in load_json_file(self.students_file):
            self.students.append(
                Student(
                    item.get("student_id", ""),
                    item.get("name", ""),
                    item.get("email", ""),
                    item.get("phone_number", ""),
                )
            )

        for item in load_json_file(self.courses_file):
            self.courses.append(
                Course(
                    item.get("course_id", ""),
                    item.get("course_name", ""),
                    item.get("trainer_name", ""),
                    int(item.get("capacity", 0)),
                )
            )

        registrations = load_json_file(self.registrations_file)
        if isinstance(registrations, list):
            self.registrations = registrations
        else:
            self.registrations = []
