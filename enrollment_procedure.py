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
        
def enroll_student():
    student_id = input("Enter Student ID: ").strip()

    student = None

    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found!")
        return

    code = input("Enter Subject Code: ").strip().upper()
    name = input("Enter Subject Name: ").strip()

    try:
        units = int(input("Enter Subject Units: "))
        if units <= 0:
            print("Units must be greater than zero.")
            return
    except ValueError:
        print("Invalid units!")
        return

    for subject in student["enrolled_subjects"]:
        if subject["code"] == code:
            print("Already enrolled in this subject!")
            return

    student["enrolled_subjects"].append({
        "code": code,
        "name": name,
        "units": units
    })

    print("Enrollment successful!")
        
def drop_subject():
    student_id = input("Enter Student ID: ").strip()

    student = None

    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found!")
        return

    if not student["enrolled_subjects"]:
        print("Student has no enrolled subjects.")
        return

    print("\nEnrolled Subjects:")

    for subject in student["enrolled_subjects"]:
        print(f"{subject['code']} - {subject['name']}")

    code = input("Enter Subject Code to drop: ").strip().upper()

    for subject in student["enrolled_subjects"]:
        if subject["code"] == code:
            student["enrolled_subjects"].remove(subject)
            print("Subject dropped successfully!")
            return

    print("Subject not found!")

def search_student():
    search = input("Enter Student ID or Name: ").strip().lower()

    found = False

    for student in students:
        if search == student["id"].lower() or search in student["name"].lower():
            print("\nStudent Found!")
            print(f"ID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Course: {student['course']}")
            print(f"Year Level: {student['year']}")
            found = True

    if not found:
        print("Student not found!")
        
def view_enrollment():
    student_id = input("Enter Student ID: ").strip()

    student = None

    for s in students:
        if s["id"] == student_id:
            student = s
            break

    if student is None:
        print("Student not found!")
        return

    print(f"\nStudent: {student['name']}")
    print("\nEnrolled Subjects:")

    total_units = 0

    if not student["enrolled_subjects"]:
        print("No enrolled subjects.")

    for subject in student["enrolled_subjects"]:
        print(f"{subject['code']} - {subject['name']} - {subject['units']} units")
        total_units += subject["units"]

    print(f"\nTotal Units: {total_units}")
    
    
while True:
    print("\n===== STUDENT ENROLLMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Enroll Student in a Subject")
    print("4. Drop a Subject")
    print("5. Search Student")
    print("6. View Student Enrollment")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_student()
        
    elif choice == "2":
        view_students()
        
    elif choice == "3":
        enroll_student()
        
    elif choice == "4":
        drop_subject()
        
    elif choice == "5":
        search_student()
        
    elif choice == "6":
        view_enrollment()
        
    elif choice == "0":
        print("Thank you for using the system!")
        break
    
    else:
        print("Invalid choice. Please try again.")