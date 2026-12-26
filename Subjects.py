from pydantic import BaseModel

class InvalidInputError(BaseException):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

    def get_message(self):
        return self.message

class Subjects():
    def __init__(self, name, marks_obtained,total_marks):
        if total_marks <= 0:
            raise InvalidInputError("Total marks must be greater than 0")
        if marks_obtained < 0 or marks_obtained > total_marks:
            raise InvalidInputError(f"Marks obtained {marks_obtained} must be between 0 and {total_marks}")
        self.name = name
        self.total_marks = int(total_marks)
        self.marks_obtained = int(marks_obtained)
        super().__init__()

    def get_name(self):
        return self.name.strip().lower()

    def __str__(self):
        return f"subject Name: {self.name}, Total Marks Obtained: {self.marks_obtained} and Marks obtained: {self.total_marks}"