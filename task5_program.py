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
def format_name(raw):
    parts = raw.strip().split(",")

    last_name = " ".join(parts[0].split()).title()
    first_name = " ".join(parts[1].split()).title()

    return last_name + ", " + first_name


def parse_student(line):
    name_part, scores_part = line.split(";")

    name = format_name(name_part)
    scores = [int(score.strip()) for score in scores_part.split(",")]

    return {
        "name": name,
        "scores": scores
    }


def letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def rank_students(students):
    for student in students:
        student["average"] = round(
            sum(student["scores"]) / len(student["scores"]), 2
        )
        student["grade"] = letter_grade(student["average"])

    ranked = sorted(
        students,
        key=lambda student: (-student["average"], student["name"])
    )

    previous_average = None
    rank = 0

    for index, student in enumerate(ranked):
        if student["average"] != previous_average:
            rank = index + 1
            previous_average = student["average"]

        student["rank"] = rank

    return ranked

def class_statistics(ranked_students):
    total = 0
    passed = 0
    failed = 0

    for student in ranked_students:
        total += student["average"]

        if student["average"] >= 60:
            passed += 1
        else:
            failed += 1

    class_average = round(total / len(ranked_students), 2)
    highest = ranked_students[0]

    return class_average, highest, passed, failed
print("== SAMPLE INPUT ==\nFirst No. of Students: (ex. 2)\nthen add students like this: \nsurname, firstname;grade1,grade2,grade3\n(Vlad, hugo;90,95,100)")
N = int(input())

students = []

for i in range(N):
    line = input()
    student = parse_student(line)
    students.append(student)

ranked_students = rank_students(students)

class_average, highest, passed, failed = class_statistics(ranked_students)


for student in ranked_students:
    print(
        f"{student['rank']}. {student['name']} | "
        f"{student['average']:.2f} | {student['grade']}"
    )

print("---")
print(f"Class average: {class_average:.2f}")
print(f"Highest: {highest['name']} ({highest['average']:.2f})")
print(f"Passed: {passed} Failed: {failed}")