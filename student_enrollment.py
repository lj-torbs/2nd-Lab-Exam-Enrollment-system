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
        print("===== STUDENT LIST =====")

        for student_id in students:
            print("Student ID:", student_id)
            print("Name:", students[student_id]["name"])
            print("Course:", students[student_id]["course"])
            print("Year Level:", students[student_id]["year_level"])
            print("Subjects:")

            if len(students[student_id]["subjects"]) == 0:
                print("No subjects enrolled.")
            else:
                for subject in students[student_id]["subjects"]:
                    print("-", subject)

            print("-------------------------")


def enroll_subject():
    student_id = input("Enter student ID: ")

    if student_id not in students:
        print("Student not found.")
    else:
        subject = input("Enter subject name: ")

        students[student_id]["subjects"].append(subject)

        print("Student enrolled in subject successfully!")


def drop_subject():
    student_id = input("Enter student ID: ")

    if student_id not in students:
        print("Student not found.")
    else:
        if len(students[student_id]["subjects"]) == 0:
            print("This student has no enrolled subjects.")
        else:
            print("\nEnrolled Subjects:")

            for subject in students[student_id]["subjects"]:
                print("-", subject)

            subject = input("Enter subject to drop: ")

            if subject in students[student_id]["subjects"]:
                students[student_id]["subjects"].remove(subject)
                print("Subject dropped successfully!")
            else:
                print("Subject not found.")


def search_student():
    if len(students) == 0:
        print("No students registered.")
    else:
        search = input("Enter student ID or name: ")
        found = False

        for student_id in students:
            if search.lower() == student_id.lower() or search.lower() in students[student_id]["name"].lower():
                print("Student ID:", student_id)
                print("Name:", students[student_id]["name"])
                print("Course:", students[student_id]["course"])
                print("Year Level:", students[student_id]["year_level"])
                print("Subjects:")

                if len(students[student_id]["subjects"]) == 0:
                    print("No subjects enrolled.")
                else:
                    for subject in students[student_id]["subjects"]:
                        print("-", subject)

                print("-------------------------")
                found = True

        if found == False:
            print("Student not found.")


while True:
    print("===== STUDENT ENROLLMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Enroll Student in a Subject")
    print("4. Drop a Subject")
    print("5. Search Student by ID or Name")
    print("0. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        enroll_subject()

    elif choice == "4":
        drop_subject()

    elif choice == "5":
        search_student()

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")
