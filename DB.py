from Student import Student
import mysql.connector

from Subjects import Subjects


class DB:
    def __init__(self):
        try:
            self.connection = mysql.connector.connect(
                host="localhost",  # Or your remote server IP
                port=3306,  # Default MySQL port
                user="root",
                password="Feb@bday09",
                database="info"
            )
            print("Connected")
        except BaseException as e:
            print("Error while connecting to database")

    def get_students(self):
        cursor = self.connection.cursor() # cursor is a control object
        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()
        student_list = []
        for student in students:
            student_new = Student(student[1],student[2])
            student_new.student_id = student[0]
            cursor.execute("SELECT * FROM subjects WHERE student_id = %s", [student[0],])
            subjects = cursor.fetchall()
            for subject in subjects:
                subject_new = Subjects(subject[2], subject[3], subject[4])
                student_new.add_subject(subject_new)
            student_list.append(student_new)

        return student_list

    def add_students(self, students):
        for student in students:
            student_id = self.add_student(student)
            for subject in student.subjects:
                self.add_subject(subject, student_id)

        self.connection.commit()

    def add_student(self, student:Student):
        cursor = self.connection.cursor()
        sql = "INSERT INTO students (name, grade) VALUES (%s, %s)"
        values = (student.name, student.grade)
        cursor.execute(sql,values)
        self.connection.commit()
        return cursor.lastrowid

    def add_subject (self, subject, student_id):
        cursor = self.connection.cursor()
        sql = "INSERT INTO subjects (student_id,subject_name, marks_obtained,total_marks) VALUES (%s, %s,%s, %s)"
        values = (student_id,subject.name, subject.marks_obtained, subject.total_marks)
        cursor.execute(sql, values)
        self.connection.commit()

    def update_student(self, student:Student):
        pass

    def delete_student(self, student_id):
        # first show student list and ask what to delete
        cursor = self.connection.cursor()
        try:
            if not self.connection.in_transaction:
                self.connection.start_transaction()
            cursor.execute("DELETE FROM subjects WHERE student_id = %s", [student_id])
            cursor.execute("DELETE FROM students WHERE rollno = %s", [student_id])

            self.connection.commit()

        except mysql.connector.Error as err:
            self.connection.rollback()
            print(f"Error while deleting student. Rolled back changes: {err}")
            return False


    def __del__(self):
        self.connection.close()