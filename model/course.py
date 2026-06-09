class course:
    def __init__(self, course_id, course_name, trainer_name,capacity):
        self.course_id = course_id
        self.course_name = course_name
        self.trainer_name = trainer_name
        self.capacity = capacity    

    def get_info(self):
        return f"Course ID: {self.course_id}, Course Name: {self.course_name}, Trainer Name: {self.trainer_name}, Capacity: {self.capacity}"