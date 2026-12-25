from Student import Student
from Subjects import Subjects, InvalidInputError
from DB import DB

class StudentTest:
    def __init__(self, num_students = 5):
        self.num_students = num_students
        self.db = DB()
        self.students = self.db.get_students()


    def take_input(self):

        raw_input = input(f"Enter student data: ").strip()
        if not raw_input:
            print("Input cannot be empty.")
            return
        else:
            return raw_input


    def start(self):
        while True:
            user_choice = self.show_menu()
            if user_choice == 0:
                print("Exiting menu...")
                break
            self.function_call(user_choice)

    def function_call(self, user_choice):
        if user_choice == 1:
            self.list_students()
        elif user_choice == 2:
            self.show_top_scorer()
        elif user_choice == 3:
            self.show_max_marks_sub()
        elif user_choice == 4:
            self.sort_by_name()
        elif user_choice == 5:
            self.sort_by_grade()
        elif user_choice == 6:
            self.sort_by_subjects_name()
        elif user_choice == 7:
            self.sort_by_subjects_marks()
        elif user_choice == 8:
            self.sort_by_avg_marks()
        elif user_choice == 9:
            self.add_student()
        elif user_choice == 10:
            self.delete_student()
        else:
            print("Invalid input. Please re-enter your choice.")
            self.show_menu()


    def show_menu(self):
        #for stu in self.students:
         #   print(f"{stu}")
        # list of students, top scorer, max marks, sort by name, sort by grade,
        # sort by marks, sort by average, add student
        print("---Menu Instructions---")
        print("Press 1 to show all students.")
        print("Press 2 to show top scorer.")
        print("Press 3 to get the maximum marks obtained in a subject.")
        print("Press 4 to sort by name.")
        print("Press 5 to sort by grade.")
        print("Press 6 to sort by subject name") # issue
        print("press 7 to sort by subject marks.") # issue
        print("Press 8 to sort by average marks.")
        print("Press 9 to add a student.")
        print("Press 10 to delete student.")
        print("Press 0 to exit menu.")

        while True:
            try:
                user_choice = int(input("Enter your choice: "))
                return user_choice
            except ValueError:
                print("Invalid input. Please re-enter your choice.")

    def list_students(self):
        if not self.students:
            print("No student found.")
            return

        for student in self.students:
            print(f"{student}\n")

    def list_students_for_delete(self):
        if not self.students:
            print("No student found.")
            return
        print("Roll No\tName\tGrade")
        for student in self.students:
            print(f"{student.student_id}\t{student.name}\t{student.grade}\n")

    def show_top_scorer(self):
        if not self.students:
            print("No student found.")
            return

        top_student = self.students[0]
        highest_score = top_student.get_total_marks()

        for student in self.students:
            current_score = student.get_total_marks()
            if current_score > highest_score:
                highest_score = current_score
                top_student = student

        print(f"Top scorer: {top_student.name} (Grade {top_student.grade}) with {highest_score} marks.")

    def show_max_marks_sub(self):
        target_subject = input("Enter subject name: ").strip().lower()
        marks = []

        for student in self.students:
            for subject in student.subjects:
                if subject.name.lower() == target_subject:
                    marks.append(subject.marks_obtained)

        if marks:
            print("Maximum marks: ", max(marks))
        else:
            print("Subject not found.")

    def sort_by_name(self):
        if not self.students:
            print("No student found.")
            return

        self.students.sort(key = Student.get_name)
        self.list_students()

    def sort_by_grade(self):
        if not self.students:
            print("No student found.")
            return

        self.students.sort(key = Student.get_grade)
        self.list_students()

    def sort_by_subjects_name(self):
        if not self.students:
            print("No student found.")
            return

        for student in self.students:
            student.subjects.sort(key = Subjects.get_name)

        self.list_students()

    def sort_by_subjects_marks(self):
        if not self.students:
            print("No student found.")
            return

        target_subject = input("Enter subject name: ")

        self.students.sort(
            key = lambda student: student.get_sub_marks(target_subject),
            reverse = True
        )
        self.list_students()

    def sort_by_avg_marks(self):
        if not self.students:
            print("No student found.")
            return

        self.students.sort(key = Student.get_avg_marks)
        self.list_students()

    def add_student(self):
        new_students = []
        print("\n---Input Instructions---")
        print("Enter two students' details separated by a pipe (|).")
        print(
            "Enter all details of one student on a single line separated by a comma (,)."
        )
        print(
            "Separate the 3 subjects with spaces, formatted as- SubjectName:MarksObtained:TotalMarks"
        )
        print("Example: Rahul, 10, Math:85:100 Science:90:100 etc\n")

        raw_input = self.take_input()
        raw_data = raw_input.split("|")

        if len(
                raw_data
        ) > self.num_students:  # len(self.students) + len(raw_data) > ____ ?
            raise InvalidInputError(
                f"Number of students if more than {self.num_students}"
            )

        for student in raw_data:
            try:
                student_data = student.split(",")

                name = student_data[0]
                grade = student_data[1]

                if not name.replace(" ", "").isalpha() or not grade.replace(
                        " ",
                        ""
                ).isdigit():
                    raise ValueError(f"Invalid student data: {student_data}")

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

                new_students.append(st)

            except (ValueError, InvalidInputError) as e:
                print(f"Invalid student data: '{student.strip()}'.")

        self.db.add_students(new_students)
        self.students = self.db.get_students()

    def delete_student(self):
        self.list_students_for_delete()

        try:
            input = int(self.take_input())
            if self.does_student_exist(input):
                self.db.delete_student(input)
                print(f"Student {input} deleted.")
            else:
                print("Student does not exists with this id")
            self.students = self.db.get_students()
            self.show_menu()

        except BaseException as e:
            print(f"Error while deleting student: {e}")

    def does_student_exist(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return True
        return False

    def __str__(self):
        str = ""
        for student in self.students:
            str = str.__add__(f"{student}")
        return str
