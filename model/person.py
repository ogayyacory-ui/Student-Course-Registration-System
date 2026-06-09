class Person:
    def __init__(self, name, email, phone_number):
        self.name = name.strip()
        self.email = email.strip()
        self.phone_number = phone_number.strip()

    def get_info(self):
        return f"Name: {self.name}\nEmail: {self.email}\nPhone Number: {self.phone_number}"
