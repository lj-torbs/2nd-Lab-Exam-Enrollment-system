
students = {}


def add_student():
    student_id = input("Enter student ID: ")

    if student_id in students:
        print("Student ID already exists.")
    else:
        name = input("Enter student name: ")
        course = input("Enter course: ")
        year_level = input("Enter year level: ")

        students[student_id] = {
            "name": name,
            "course": course,
            "year_level": year_level,
            "subjects": []
        }

        print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("No students registered.")
    else:
        print("\n===== STUDENT LIST =====")

        for student_id in students:
            print("Student ID:", student_id)
            print("Name:", students[student_id]["name"])
            print("Course:", students[student_id]["course"])
            print("Year Level:", students[student_id]["year_level"])
            print("-------------------------")


while True:
    print("\n===== STUDENT ENROLLMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
