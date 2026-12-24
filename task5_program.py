# Task 5: Class report (15 points)
#
# Combine your work from Tasks 2 and 3 into one program. Copy and paste the functions you need
# from your own earlier files (letter_grade and format_name are a good start).
#
# Input (use input()):
#     line 1:      the number of students, N
#     next N lines: a student in this shape:   last, first;score1,score2,score3
#                   (the name can have messy spaces and capitals, the scores are whole numbers,
#                   and a student can have any number of scores)
#
# Example input:
#     3
#     lim, ana;90,95,100
#     cruz, ben;80,85,90
#       dela CRUZ,  juan  carlo ;70,75,80
#
# Output, in this order:
#   1. One line per student, best average first (equal averages: names A to Z):
#          <rank>. <Last, First> | <average with 2 decimals> | <letter grade>
#      The average is rounded to 2 decimals BEFORE ranking and grading.
#      Equal averages share the same rank, and the next rank skips ahead: 1, 1, 3.
#      Names are cleaned with format_name from Task 2. Letter grades work as in Task 2.
#   2. A line with exactly three dashes:   ---
#   3. Class average (the average of the students' averages, rounded to 2 decimals):
#          Class average: 82.50
#   4. The top student (the first line of the table):
#          Highest: Lim, Ana (95.00)
#   5. A student passes with an average of 60.00 or more:
#          Passed: 3 Failed: 1
#
# RULE: never put text inside input(). The tests type the answers for you and compare your printed lines.

# TODO: write your program below

def letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    return "F"
    pass


def average(scores, drop_lowest=False):
    if not scores:
        return 0.0
    keep_scores =sorted(scores)
    if drop_lowest and len(keep_scores) > 1:
        keep_scores = keep_scores[1:]
    avg = round(sum(keep_scores) / len(keep_scores), 2)
    return avg
    pass


def format_name(raw):
    last, first = raw.split(",")
    last = last.strip().title()
    first = first.strip().title()
    return f"{last}, {first}"
    pass

def student_id(last, first, year, number):
    initials = last[0].upper() + first[0].upper()
    return f"{str(year)[-2:]}-{initials}-{str(number).zfill(4)}"
    pass

def rank_students(students):
    ranked_students = sorted(students, key=lambda student: sum(student["scores"]) / len(student["scores"]), reverse=True)
    return [student["name"] for student in ranked_students]
    pass


def honor_roll(students, minimum=90):
    ranked_students = sorted(students, key=lambda student: sum(student["scores"]) / len(student["scores"]), reverse=True)
    return [student["name"] for student in ranked_students if sum(student["scores"]) / len(student["scores"]) >= minimum]

def group_by_section(students):
    grouped = {}
    for student in students:
        section = student["section"]
        name = student["name"]
        if section not in grouped:
            grouped[section] = []
        grouped[section].append(name)
    pass


def section_averages(students):
    averages = {}
    for student in students:
        section = student["section"]
        avg = sum(student["scores"]) / len(student["scores"])
        if section not in averages:
            averages[section] = []
        averages[section].append(avg)
    for section in averages:
        averages[section] = round(sum(averages[section]) / len(averages[section]), 2)
    return averages
    pass


def most_improved(before, after):
    old = {student["name"]: sum(student["scores"]) / len(student["scores"]) for student in before}
    new = {student["name"]: sum(student["scores"]) / len(student["scores"]) for student in after}
    improvements = {name: round(new[name] - old[name], 2) for name in old}
    max_gain = max(improvements.values())
    best_students = [name for name, gain in improvements.items() if gain == max_gain]
    return (min(best_students), max_gain)
    pass


def main():
    sections = {}

    while True:
        parts = input().split()
        if not parts:
            continue

        command = parts[0].upper()

        if command == "QUIT":
            print("Goodbye")
            break

        elif command in ("ENROLL", "DROP"):
            if len(parts) < 3:
                print("Missing details")
                continue

            section = parts[1].upper()
            name = " ".join(parts[2:]).title()
            students = sections.setdefault(section, [])

            if command == "ENROLL":
                if name in students:
                    print(f"Already enrolled: {name}")
                elif len(students) >= 3:
                    print(f"Section {section} is full")
                else:
                    students.append(name)
                    print(f"Enrolled: {name} in {section}")
            elif name in students:
                students.remove(name)
                print(f"Dropped: {name} from {section}")
            else:
                print(f"Not found: {name} in {section}")

        elif command == "LIST":
            if len(parts) < 2:
                print("Missing details")
                continue

            section = parts[1].upper()
            students = sections.get(section, [])
            names = ", ".join(sorted(students)) or "empty"
            print(f"{section} ({len(students)}/3): {names}")

        elif command == "COUNT":
            total = sum(len(students) for students in sections.values())
            print(f"Total enrolled: {total}")

        else:
            print(f"Unknown command: {command}")
