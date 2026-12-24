# Student Enrollment System
# Feature 1: Add a student (ID, name, course, year level)
# Feature 2: View all students

students = {}  # student ID -> student record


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
        "subjects": [],  # used by the enroll and drop features later
    }
    return True, "Added student: " + name + " (" + student_id + ")"


def list_students(students):
    # returns the lines to print, so the function does not print by itself
    if len(students) == 0:
        return ["No students yet."]
    lines = []
    for student_id in sorted(students):  # sorted() does not change the dictionary
        s = students[student_id]
        lines.append(
            student_id + " | " + s["name"] + " | " + s["course"] + " | Year " + str(s["year_level"])
        )
    return lines


def main():
    while True:
        print()
        print("=== Student Enrollment System ===")
        print("1. Add a student")
        print("2. View all students")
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
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()