from pydantic import BaseModel


class Student():
    def __init__(self, name, grade, num_subjects = 3):
        self.name = name
        self.grade = grade
        self.num_subjects = num_subjects
        self.subjects = []
        self.student_id = 0
        super().__init__()

    def add_subject(self, subject):
        self.subjects.append(subject)

    def add_subjects(self, subjects):
        for subject in subjects:
            self.add_subject(subject)



    def get_total_marks(self):
        return sum(subject.marks_obtained for subject in self.subjects)

    def get_avg_marks(self):
        avg_marks = self.get_total_marks() / self.num_subjects
        return avg_marks

    def get_name(self):
        return self.name.strip().lower()

    def get_grade(self):
        return int(self.grade.strip())

    def get_sub_marks(self, target_subject):
        for subject in self.subjects:
            if subject.name.strip().lower() == target_subject.strip().lower():
                return subject.marks_obtained
        return 0

    def __str__(self):
        str = f"Name: {self.name}, Grade: {self.grade} and Subjects are :\n"
        for subject in self.subjects:
            str = str.__add__(f"{subject}\n")
        return str

