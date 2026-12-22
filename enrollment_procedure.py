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
    
def view_students():
    if not students:
        print("No students found.")
        return

    for student in students:
        print("\n-------------------------")
        print(f"ID: {student['id']}")
        print(f"Name: {student['name']}")
        print(f"Course: {student['course']}")
        print(f"Year Level: {student['year']}")
        
        
while True:
    print("\n===== STUDENT ENROLLMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()
        
    elif choice == "2":
        view_students()
        
    elif choice == "0":
        print("Thank you for using the system!")
        break
    
    else:
        print("Invalid choice. Please try again.")