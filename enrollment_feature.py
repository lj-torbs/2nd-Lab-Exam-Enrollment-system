students = []

subjects = [
    {"code": "IT101", "name": "Introduction to Computing", "units": 3},
    {"code": "IT102", "name": "Computer Programming", "units": 3},
    {"code": "IT103", "name": "Data Structures", "units": 3},
    {"code": "IT104", "name": "Database Management", "units": 3}
]


def add_student():
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ").strip().upper()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists.")
            return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()
    year_level = input("Enter Year Level: ").strip()

    if not name or not course or not year_level:
        print("All fields are required.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "year_level": year_level,
        "subjects": []
    })

    print("Student added successfully!")


def view_all_students():
    print("\n--- ALL STUDENTS ---")

    if not students:
        print("No students registered yet.")
        return

    for student in students:
        print("------------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Year Level:", student["year_level"])


def enroll_student():
    print("\n--- ENROLL STUDENT IN SUBJECT ---")

    student_id = input("Enter Student ID: ").strip().upper()

    student = None

    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found.")
        return

    print("\nAvailable Subjects:")

    for subject in subjects:
        print(
            subject["code"],
            "-",
            subject["name"],
            "-",
            subject["units"],
            "units"
        )

    subject_code = input("Enter Subject Code: ").strip().upper()

    selected_subject = None

    for subject in subjects:
        if subject["code"] == subject_code:
            selected_subject = subject
            break

    if selected_subject is None:
        print("Subject not found.")
        return

    for enrolled in student["subjects"]:
        if enrolled["code"] == subject_code:
            print("Student is already enrolled in this subject.")
            return

    student["subjects"].append(selected_subject.copy())

    print("Student enrolled successfully!")


def main():
    while True:
        print("\n===== ENROLLMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Enroll Student in Subject")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_all_students()
        elif choice == "3":
            enroll_student()
        elif choice == "0":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()  