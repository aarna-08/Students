from Student import Student
from Subjects import Subjects, InvalidInputError

class StudentTest:
    def __init__(self, num_students = 5):
        self.num_students = num_students
        self.students = []

    def take_input(self):
        print("\n---Input Instructions---")
        print("Enter all details of one student on a single line separated by a comma (,).")
        print("Separate the 3 subjects with spaces, formatted as- SubjectName:MarksObtained:TotalMarks")
        print("Example: Rahul, 10, Math:85:100 Science:90:100 etc\n")

        raw_data = input(f"Enter student data: ").strip().split("|")

        if len(raw_data) > self.num_students:
            raise InvalidInputError(f"Number of students if more than {self.num_students}")

        for student in raw_data:
            student_data = student.split(",")

            name = student_data[0]
            grade = student_data[1]
            st = Student(name, grade)

            subjects = student_data[2]

            subject_list = subjects.strip().split(" ")

            for subject in subject_list:
                subject_parts = subject.split(":")

                subject_name = subject_parts[0]
                marks_obtained = int(subject_parts[1])
                total_marks = int(subject_parts[2])

                subject = Subjects(subject_name, marks_obtained, total_marks)
                st.add_subject(subject)

            self.students.append(st)

    def start(self):
        try:
            self.show_menu()
        except InvalidInputError as iie:
            print(f"Invalid Input: {iie}. Please re-enter the student line")
            self.show_menu()

    def show_menu(self):
        # list of students, top scorer, max marks, sort by name, sort by marks, sort by average, add student
        

    def __str__(self):
        str = ""
        for student in self.students:
            str = str.__add__(f"{student}")
        return str
