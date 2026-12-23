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
def format_name(last, first):
    last = " ".join(last.split()).title()
    first = " ".join(first.split()).title()
    return f"{last}, {first}"

def letter_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

students = []

N = int(input())

for i in range(N):
    line = input()

    name_part, score_part = line.split(";")

    last, first = name_part.split(",")

    name = format_name(last, first)

    scores = [int(score.strip()) for score in score_part.split(",")]

    average = round(sum(scores) / len(scores), 2)

    grade = letter_grade(average)

    students.append({
        "name": name,
        "average": average,
        "grade": grade
    })

students.sort(key=lambda student: (-student["average"], student["name"]))


previous_average = None
rank = 0

for i, student in enumerate(students):
    if student["average"] != previous_average:
        rank = i + 1

    print(f" {rank}. {student["name"]} | {student["average"]:.2f} | {student["grade"]}")

    previous_average = student["average"]

print("---")

if N > 0:
    class_average = round(
        sum(student["average"] for student in students) / N, 2
    )

    print(f"class average: {class_average: .2f}")

    highest = student[0]
    highest_name = highest["name"]
    highest_average = highest["average"]

    print(f"Highest: {highest_name} ({highest_average:.2f})")

    passed = sum(1 for student in students if student ["average"])
    failed = N - passed

    print(f"passed: {passed} Failed: {failed}")
else:
    print("Class average: 0.00")
    print("Highest: None (0.00)") 
    print("Passed: 0 Failed: 0")   