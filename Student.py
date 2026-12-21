class Student:
    def __init__(self, name, grade, num_subjects = 3):
        self.name = name
        self.grade = grade
        self.num_subjects = num_subjects
        self.subjects = []

    def add_subject(self, subject):
        self.subjects.append(subject)

    def __str__(self):
        str = f"Name: {self.name}, Grade: {self.grade} and Subjects are :"
        for subject in self.subjects:
            str = str.__add__(f"{subject}\n")
        return str

