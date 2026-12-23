students = []

subjects = [
    {"code": "IT101", "name": "Introduction to Computing", "units": 3},
    {"code": "IT102", "name": "Computer Programming", "units": 3},
    {"code": "IT103", "name": "Data Structures", "units": 3},
    {"code": "IT104", "name": "Database Management", "units": 3}
]


def add_student():
    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()
    year_level = input("Enter Year Level: ").strip()

    if not student_id or not name or not course or not year_level:
        print("All fields are required.")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists.")
            return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "year": year_level,
        "subjects": []
    }

    students.append(student)
    print("Student added successfully!")


def view_all_students():
    if not students:
        print("No students registered.")
        return

    print("\n--- ALL STUDENTS ---")

    for student in students:
        print("-------------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Year Level:", student["year"])


def enroll_student():
    student_id = input("Enter Student ID: ").strip()

    student = None
    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found.")
        return

    print("\n--- AVAILABLE SUBJECTS ---")
    for subject in subjects:
        print(subject["code"], "-", subject["name"],
              "-", subject["units"], "units")

    subject_code = input("Enter Subject Code: ").strip().upper()

    selected_subject = None
    for subject in subjects:
        if subject["code"] == subject_code:
            selected_subject = subject
            break

    if selected_subject is None:
        print("Invalid subject code.")
        return

    for enrolled in student["subjects"]:
        if enrolled["code"] == subject_code:
            print("Student is already enrolled in this subject.")
            return

    student["subjects"].append(selected_subject.copy())
    print("Student enrolled successfully!")


def drop_subject():
    student_id = input("Enter Student ID: ").strip()

    student = None
    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found.")
        return

    if not student["subjects"]:
        print("Student is not enrolled in any subjects.")
        return

    print("\n--- ENROLLED SUBJECTS ---")
    for subject in student["subjects"]:
        print(subject["code"], "-", subject["name"])

    subject_code = input("Enter Subject Code to Drop: ").strip().upper()

    for subject in student["subjects"]:
        if subject["code"] == subject_code:
            student["subjects"].remove(subject)
            print("Subject dropped successfully!")
            return

    print("Subject not found in student's enrollment.")


def search_student():
    search = input("Enter Student ID or Name: ").strip().lower()

    if not search:
        print("Please enter a Student ID or Name.")
        return

    found = False

    for student in students:
        if search == student["id"].lower() or search in student["name"].lower():
            print("\n--- STUDENT FOUND ---")
            print("Student ID:", student["id"])
            print("Name:", student["name"])
            print("Course:", student["course"])
            print("Year Level:", student["year"])
            found = True

    if not found:
        print("No matching student found.")


def view_enrolled_subjects():
    student_id = input("Enter Student ID: ").strip()

    student = None
    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found.")
        return

    print("\n--- ENROLLED SUBJECTS ---")
    print("Student:", student["name"])
    print("Student ID:", student["id"])

    if not student["subjects"]:
        print("No enrolled subjects.")
        print("Total Units: 0")
        return

    total_units = 0

    for subject in student["subjects"]:
        print(subject["code"], "-", subject["name"],
              "-", subject["units"], "units")
        total_units += subject["units"]

    print("-------------------------")
    print("Total Units:", total_units)


def main():
    while True:
        print("\n===== ENROLLMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Enroll Student in Subject")
        print("4. Drop Subject")
        print("5. Search Student by ID/Name")
        print("6. View Enrolled Subjects and Total Units")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            enroll_student()
        elif choice == "4":
            drop_subject()
        elif choice == "5":
            search_student()
        elif choice == "6":
            view_enrolled_subjects()
        elif choice == "0":
            print("Exiting Enrollment System...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
