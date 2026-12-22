students = []

def add_student(students):
    student_id = input("Enter Student ID: ").strip().upper()
    if not student_id:
        print("Student ID is required!")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()
    year_level = input("Enter Year Level: ").strip()

    students.append({
        "id": student_id,
        "name": name,
        "course": course,
        "year_level": year_level,
        "subjects": [],
    })
    print("Student added successfully!")

def view_students(students):
    if not students:
        print("No students registered.")
        return

    for student in students:
        print("----------------------")
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Course:", student["course"])
        print("Year Level:", student["year_level"])

def enroll_student(students):
    student_id = input("Enter Student ID: ").strip().upper()

    for student in students:
        if student["id"] == student_id:
            code = input("Enter Subject Code: ").strip().upper()
            units = input("Enter Units: ").strip()

            if not code or not units.isdigit() or int(units) == 0:
                print("Invalid subject details")
                return

            for subject in student["subjects"]:
                if subject["code"] == code:
                    print("Already enrolled in that subject")
                    return

            student["subjects"].append({"code": code, "units": int(units)})
            print("Enrolled successfully!")
            return

    print("Student not found.")

def drop_subject(students):
    student_id = input("Enter Student ID: ").strip().upper()

    for student in students:
        if student["id"] == student_id:
            code = input("Enter Subject Code to drop: ").strip().upper()

            for subject in student["subjects"]:
                if subject["code"] == code:
                    student["subjects"].remove(subject)
                    print("Subject dropped successfully!")
                    return

            print("Not enrolled in that subject")
            return

    print("Student not found.")

def search_student(students):
    keyword = input("Enter Student ID or Name: ").strip().lower()
    found = False

    for student in students:
        if student["id"].lower() == keyword or student["name"].lower() == keyword:
            print("----------------------")
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Course:", student["course"])
            print("Year Level:", student["year_level"])
            found = True

    if not found:
        print("Student not found.")

def view_subjects(students):
    student_id = input("Enter Student ID: ").strip().upper()

    for student in students:
        if student["id"] == student_id:
            if not student["subjects"]:
                print("No subjects enrolled.")

            total = 0
            for subject in student["subjects"]:
                print(subject["code"], "-", subject["units"], "units")
                total += subject["units"]

            print("Total units:", total)
            return

    print("Student not found.")

while True:
    choice = input("1-Add  2-View  3-Enroll  4-Drop  5-Search  6-Subjects  0-Exit: ").strip()

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "3":
        enroll_student(students)
    elif choice == "4":
        drop_subject(students)
    elif choice == "5":
        search_student(students)
    elif choice == "6":
        view_subjects(students)
    elif choice == "0":
        break
    else:
        print("Invalid choice")