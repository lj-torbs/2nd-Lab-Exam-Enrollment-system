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

def letter_grade(avg):
    if avg >= 90:
        return "A"
    if avg >= 80:
        return "B"
    if avg >= 70:
        return "C"
    if avg >= 60:
        return "D"
    return "F"


def format_name(raw):
    last, first = raw.split(",", 1)
    return " ".join(last.split()).title() + ", " + " ".join(first.split()).title()


count = int(input())
students = []
for _ in range(count):
    name_part, score_part = input().split(";", 1)
    name = format_name(name_part)
    scores = [int(score.strip()) for score in score_part.split(",") if score.strip()]
    avg = sum(scores) / len(scores) if scores else 0.0
    rounded_avg = round(avg, 2)
    students.append({"name": name, "average": rounded_avg, "grade": letter_grade(rounded_avg)})

students.sort(key=lambda student: (-student["average"], student["name"]))
previous_average = None
rank = 0
for index, student in enumerate(students, start=1):
    if student["average"] != previous_average:
        rank = index
        previous_average = student["average"]
    print(f"{rank}. {student['name']} | {student['average']:.2f} | {student['grade']}")

print("---")
class_average = round(sum(student["average"] for student in students) / len(students), 2) if students else 0.0
print(f"Class average: {class_average:.2f}")
if students:
    top = students[0]
    print(f"Highest: {top['name']} ({top['average']:.2f})")
passed = sum(student["average"] >= 60 for student in students)
print(f"Passed: {passed} Failed: {len(students) - passed}")
