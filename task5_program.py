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
    else:
        return "F"
def format_name(raw):
    parts = raw.strip().split(",")
    last = " ".join(parts[0].split()).title()
    first = " ".join(parts[1].spliy()).title()
    return last + ", " + first
n = int(input())
students = []
for i in range(n):
    line = input()
    name_parts, scores_part = line.split(";")
    name = format_name(name_part)
    scores = [
        int(score.strip())
        for score in scores_part.split(",")
    ]
    raw_average = sum(scores) / len(scores)
    avg = round(raw_average, 2)
    
    students.append({
        "name": name,
        "average": avg,
        "grade": letter_grade(avg)
    })
students.sort(
    key=lambda student: (
        -student["average"],
        student["name"].casefold()
    )
)
previous_average = None
rank = 0
for index, student in enumerate(students):
    avg = student["average"]
    if avg != previous_average:
        rank = index + 1
    print(
        f"{rank}. {student['name']} | "
        f"{avg:.2f} | {student['grade']}"
    )
    previous_average = avg

print("---")
if students:
    class_average = sum(
        student["average"] for student in students
    ) / len(students)
else:
    class_average = 0
print(f"Class average: {class_average:.2f}")

if students:
    top = students[0]
    last, first = top["name"].split(", ", 1)
    print(f"Highest: {last}, {first} ({top['average']:.2f})")
else:
    print("Highest: None")

passed = sum(
    1 for student in students
    if student["average"] >= 60
)
failed = len(students) - passed
print(f"Passed: {passed} failed: {failed}")