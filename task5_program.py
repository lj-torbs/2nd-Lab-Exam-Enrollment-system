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
    first = " ".join(parts[1].split()).title()
    
    return last + ", " + first

students = []

n = int(input())

for i in range(n):
    line = input()

    parts = line.split(";")

    name = format_name(parts[0])

    scores = []

    for score in parts[1].split(","):
        scores.append(int(score.strip()))

    avg = round(sum(scores) / len(scores), 2)

    students.append({
        "name": name,
        "average": avg,
        "grade": letter_grade(avg)
    })

students.sort(key=lambda x: (-x["average"], x["name"]))

print("---")

previous_average = None
rank = 0

for i in range(len(students)):
    student = students[i]

    if student["average"] != previous_average:
        rank = i + 1

        print(
            str(rank) + ". " +
            student["name"] + " | " +
            format(student["average"], ".2f") + " | " +
            student["grade"]
        )

        previous_average = student["average"]

class_total = 0
passed = 0
failed = 0

for student in students:
    class_total += student["average"]

    if student["average"] >= 60:
        passed += 1
    else:
        failed += 1

class_average = round(class_total / len(students), 2)

print("---")
print("Class average:", format(class_average, ".2f"))

if len(student) > 0:
    top = students[0]
    print("Highest:", top["name"], "(" + format(top["average"], ".2f") + ")")

print("Passed:", passed, "Failed:", failed)
