students = {}


def add_student():
  student_id = input("Enter Student ID: ").strip()
  if student_id in students:
    print("Student ID already exists.")
    return

  name = input("Enter Full Name: ").strip()
  course = input("Enter Course: ").strip().upper()
  year_level = input("Enter Year Level: ").strip()

  students[student_id] = {
      "id": student_id,
      "name": name,
      "course": course,
      "year_level": year_level,
      "subjects": {},
  }
  print(f"Student {name} ({student_id}) added successfully!")


def view_students():
  if not students:
    print("No students found.")
    return

  print("\n--- LIST OF STUDENTS ---")
  for s in students.values():
    print(f"ID: {s['id']} | Name: {s['name']} | Course: {s['course']} | Year: {s['year_level']}")


def enroll_subject():
  student_id = input("Enter Student ID to enroll: ").strip()
  if student_id not in students:
    print("Student not found.")
    return

  subject_code = input("Enter Subject Code (e.g., IT 5/L): ").strip().upper()
  if subject_code in students[student_id]["subjects"]:
    print("Student is already enrolled in this subject.")
    return

  subject_name = input("Enter Subject Name: ").strip()
  try:
    units = int(input("Enter Units: ").strip())
    if units <= 0:
      print("Units must be a positive number.")
      return
  except ValueError:
    print("Invalid input. Units must be a number.")
    return

  students[student_id]["subjects"][subject_code] = {
      "name": subject_name,
      "units": units,
  }
  print(f"Enrolled {students[student_id]['name']} in {subject_code} ({units} units).")


def drop_subject():
  student_id = input("Enter Student ID: ").strip()
  if student_id not in students:
    print("Student not found.")
    return

  subjects = students[student_id]["subjects"]
  if not subjects:
    print("Student is not enrolled in any subjects.")
    return

  subject_code = input("Enter Subject Code to drop: ").strip().upper()
  if subject_code not in subjects:
    print("Subject not found in student's enrolled subjects.")
    return

  del subjects[subject_code]
  print(f"Dropped {subject_code} for {students[student_id]['name']}.")


def search_student():
  query = input("Enter Student ID or Name to search: ").strip().lower()
  if not query:
    print("Search query cannot be empty.")
    return

  found = []
  for s in students.values():
    if query in s["id"].lower() or query in s["name"].lower():
      found.append(s)

  if not found:
    print("No matching student found.")
    return

  print("\n--- SEARCH RESULTS ---")
  for s in found:
    print(f"ID: {s['id']} | Name: {s['name']} | Course: {s['course']} | Year: {s['year_level']}")


def view_enrolled_subjects():
  student_id = input("Enter Student ID: ").strip()
  if student_id not in students:
    print("Student not found.")
    return

  student = students[student_id]
  subjects = student["subjects"]
  print(f"\n--- ENROLLED SUBJECTS FOR {student['name']} ({student['id']}) ---")
  if not subjects:
    print("No subjects enrolled yet.")
    return

  total_units = 0
  for code, info in subjects.items():
    print(f"{code}: {info['name']} ({info['units']} units)")
    total_units += info["units"]
  print(f"Total Units: {total_units}")


def main():
  while True:
    print("\n=== ENROLLMENT SYSTEM ===")
    print("1. Add a student")
    print("2. View all students")
    print("3. Enroll a student in a subject")
    print("4. Drop a subject")
    print("5. Search a student by ID or name")
    print("6. View a student's enrolled subjects and total units")
    print("0. Exit")
    choice = input("Choose an option: ").strip()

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
    elif choice == "6":
      view_enrolled_subjects()
    elif choice == "0":
      print("Goodbye!")
      break
    else:
      print("Invalid option. Please try again.")


if __name__ == "__main__":
  main()