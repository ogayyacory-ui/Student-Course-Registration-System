class person:
    def __init__(self, name, email, phone_number):
        self.name = name
        self.email = email
        self.phone_number = phone_number

    def get_info(self):
        return f"Name: {self.name}, Email: {self.email}, Phone Number: {self.phone_number}"