students = []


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

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "year_level": year_level,
        "subjects": []
    }

    students.append(student)
    print("Student added successfully!")


def main():
    while True:
        print("\n===== ENROLLMENT SYSTEM =====")
        print("1. Add Student")
        print("0. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "0":
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()