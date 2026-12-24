# Student Enrollment System
# Feature 1: Add a student (ID, name, course, year level)
# Feature 2: View all students
# Feature 3: Enroll a student in a subject
# Feature 4: Drop a subject
# Feature 5: Search a student by ID or name
# Feature 6: View a student's enrolled subjects and total units

students = {}  # student ID -> student record

# subject code -> title and units (sample list, change it if your teacher gave one)
subjects = {
    "IT101": {"title": "Intro to Computing", "units": 3},
    "IT102": {"title": "Programming 1", "units": 3},
    "IT103": {"title": "Discrete Math", "units": 3},
    "IT104": {"title": "Database Systems", "units": 3},
    "PE101": {"title": "Physical Education 1", "units": 2},
}


def add_student(students, student_id, name, course, year_level):
    student_id = student_id.strip().upper()
    name = " ".join(name.split()).title()
    course = course.strip().upper()

    if student_id == "" or name == "" or course == "":
        return False, "ID, name, and course cannot be empty."
    if student_id in students:
        return False, "A student with ID " + student_id + " already exists."
    if not year_level.strip().isdigit():
        return False, "Year level must be a number."
    year_level = int(year_level)
    if year_level < 1 or year_level > 4:
        return False, "Year level must be from 1 to 4."

    students[student_id] = {
        "name": name,
        "course": course,
        "year_level": year_level,
        "subjects": [],  # subject codes, used by enroll and drop
    }
    return True, "Added student: " + name + " (" + student_id + ")"


def student_line(student_id, student):
    return (
        student_id + " | " + student["name"] + " | " + student["course"]
        + " | Year " + str(student["year_level"])
    )


def list_students(students):
    # returns the lines to print, so the function does not print by itself
    if len(students) == 0:
        return ["No students yet."]
    lines = []
    for student_id in sorted(students):  # sorted() does not change the dictionary
        lines.append(student_line(student_id, students[student_id]))
    return lines


def list_subjects(subjects):
    lines = []
    for code in sorted(subjects):
        s = subjects[code]
        lines.append(code + " | " + s["title"] + " | " + str(s["units"]) + " units")
    return lines


def enroll_student(students, subjects, student_id, subject_code):
    student_id = student_id.strip().upper()
    subject_code = subject_code.strip().upper()

    if student_id == "" or subject_code == "":
        return False, "Student ID and subject code cannot be empty."
    if student_id not in students:
        return False, "No student with ID " + student_id + "."
    if subject_code not in subjects:
        return False, "No subject with code " + subject_code + "."
    if subject_code in students[student_id]["subjects"]:
        return False, students[student_id]["name"] + " is already enrolled in " + subject_code + "."

    students[student_id]["subjects"].append(subject_code)
    return True, "Enrolled " + students[student_id]["name"] + " in " + subject_code + " (" + subjects[subject_code]["title"] + ")"


def drop_subject(students, student_id, subject_code):
    student_id = student_id.strip().upper()
    subject_code = subject_code.strip().upper()

    if student_id == "" or subject_code == "":
        return False, "Student ID and subject code cannot be empty."
    if student_id not in students:
        return False, "No student with ID " + student_id + "."
    if subject_code not in students[student_id]["subjects"]:
        return False, students[student_id]["name"] + " is not enrolled in " + subject_code + "."

    students[student_id]["subjects"].remove(subject_code)
    return True, "Dropped " + subject_code + " for " + students[student_id]["name"]


def search_students(students, keyword):
    # an exact ID match wins; otherwise match any part of the name (any capitalization)
    keyword = " ".join(keyword.split())
    if keyword == "":
        return []
    key_id = keyword.upper()
    if key_id in students:
        return [key_id]
    key_name = keyword.lower()
    found = []
    for student_id in sorted(students):
        if key_name in students[student_id]["name"].lower():
            found.append(student_id)
    return found


def student_subjects(students, subjects, student_id):
    # returns (found, lines); the last line is the total units
    student_id = student_id.strip().upper()
    if student_id == "":
        return False, ["Student ID cannot be empty."]
    if student_id not in students:
        return False, ["No student with ID " + student_id + "."]

    student = students[student_id]
    lines = [student_line(student_id, student)]
    total_units = 0
    if len(student["subjects"]) == 0:
        lines.append("  Not enrolled in any subject.")
    else:
        for code in student["subjects"]:
            units = subjects[code]["units"]
            total_units = total_units + units
            lines.append("  " + code + " | " + subjects[code]["title"] + " | " + str(units) + " units")
    lines.append("Total units: " + str(total_units))
    return True, lines


def main():
    while True:
        print()
        print("=== Student Enrollment System ===")
        print("1. Add a student")
        print("2. View all students")
        print("3. Enroll a student in a subject")
        print("4. Drop a subject")
        print("5. Search a student by ID or name")
        print("6. View a student's subjects and total units")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            student_id = input("Student ID: ")
            name = input("Name: ")
            course = input("Course: ")
            year_level = input("Year level (1-4): ")
            ok, message = add_student(students, student_id, name, course, year_level)
            print(message)
        elif choice == "2":
            for line in list_students(students):
                print(line)
        elif choice == "3":
            print("Available subjects:")
            for line in list_subjects(subjects):
                print("  " + line)
            student_id = input("Student ID: ")
            subject_code = input("Subject code: ")
            ok, message = enroll_student(students, subjects, student_id, subject_code)
            print(message)
        elif choice == "4":
            student_id = input("Student ID: ")
            subject_code = input("Subject code to drop: ")
            ok, message = drop_subject(students, student_id, subject_code)
            print(message)
        elif choice == "5":
            keyword = input("Enter ID or name: ")
            matches = search_students(students, keyword)
            if len(matches) == 0:
                print("No student found.")
            else:
                for student_id in matches:
                    print(student_line(student_id, students[student_id]))
        elif choice == "6":
            student_id = input("Student ID: ")
            found, lines = student_subjects(students, subjects, student_id)
            for line in lines:
                print(line)
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()