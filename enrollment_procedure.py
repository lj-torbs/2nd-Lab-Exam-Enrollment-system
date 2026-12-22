students = []


def add_student():
    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()
    year = input("Enter Year Level: ").strip()

    if not student_id or not name or not course or not year:
        print("All fields are required!")
        return

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "year": year,
        "enrolled_subjects": []
    })

    print("Student added successfully!")
    
    
while True:
    print("\n===== STUDENT ENROLLMENT SYSTEM =====")
    print("1. Add Student")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()
        
    elif choice == "0":
        print("Thank you for using the system!")
        break
    
    else:
        print("Invalid choice. Please try again.")