import json
import os

from model.student import student as StudentModel
from model.course import course as CourseModel


class SchoolSystem:
    def __init__(self):
        self.students = []
        self.courses = []
        self.registrations = []
        self.data_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
        self.students_file = os.path.join(self.data_dir, "students.json")
        self.courses_file = os.path.join(self.data_dir, "courses.json")
        self.registrations_file = os.path.join(self.data_dir, "registrations.json")

    def add_student(self, student):
        self.students.append(student)

    def add_course(self, course):
        self.courses.append(course)

    def get_students(self):
        return [student.get_info() for student in self.students]

    def get_courses(self):
        return [course.get_info() for course in self.courses]

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def find_course_by_id(self, course_id):
        for course in self.courses:
            if course.course_id == course_id:
                return course
        return None

    def register_student_to_course(self, student_id, course_id):
        student = self.find_student_by_id(student_id)
        if not student:
            return "Student not found."

        course = self.find_course_by_id(course_id)
        if not course:
            return "Course not found."

        for registration in self.registrations:
            if registration["student_id"] == student_id and registration["course_id"] == course_id:
                return "Student is already registered for this course."

        students_in_course = self.get_students_in_course(course_id)
        if len(students_in_course) >= int(course.capacity):
            return "Course capacity has been reached."

        self.registrations.append({"student_id": student_id, "course_id": course_id})
        return "Student registered for course successfully!"

    def get_students_in_course(self, course_id):
        student_ids = [reg["student_id"] for reg in self.registrations if reg["course_id"] == course_id]
        return [self.find_student_by_id(student_id).get_info() for student_id in student_ids if self.find_student_by_id(student_id)]

    def get_courses_for_student(self, student_id):
        course_ids = [reg["course_id"] for reg in self.registrations if reg["student_id"] == student_id]
        return [self.find_course_by_id(course_id).get_info() for course_id in course_ids if self.find_course_by_id(course_id)]

    def save_data(self):
        os.makedirs(self.data_dir, exist_ok=True)

        with open(self.students_file, "w", encoding="utf-8") as f:
            json.dump([
                {
                    "student_id": student.student_id,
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
                    "capacity": int(course.capacity),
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
            self.students.append(StudentModel(item.get("student_id", ""), item.get("email", ""), item.get("phone_number", "")))

        for item in load_json_file(self.courses_file):
            self.courses.append(
                CourseModel(
                    item.get("course_id", ""),
                    item.get("course_name", ""),
                    item.get("trainer_name", ""),
                    int(item.get("capacity", 0)),
                )
            )

        self.registrations = load_json_file(self.registrations_file)
