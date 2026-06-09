class student:
    def __init__(self, student_id, email, phone_number):
        self.student_id = student_id
        self.email = email
        self.phone_number = phone_number

    def get_info(self):
        return f"Student ID: {self.student_id}, Email: {self.email}, Phone Number: {self.phone_number}"