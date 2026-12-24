class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def view_students(self):
        if not self.students:
            print("No students found.")
        else:
            for student in self.students:
                student.display_info()
                print("--------------------")

    def search_student(self, search):
        found = False

        for student in self.students:
         if (student.student_id.lower() == search.lower()
                or student.name.lower() == search.lower()):

            student.display_info()
            found = True

        if not found:
            print("Student not found.")