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

    
def average(scores):
    if len(scores) == 0:
        return 0.0

    return round(sum(scores) / len(scores), 2)


def format_name(raw):
    parts = raw.strip().split(",")

    last = " ".join(parts[0].split()).title()
    first = " ".join(parts[1].split()).title()

    return last + ", " + first

n = int(input())
students = []

for i in range(n):
    line = input()
    parts = line.split(";")

    name = format_name(parts[0])

    scores = []
    for score in parts[1].split(","):
        scores.append(int(score.strip()))

    avg = average(scores)
    grade = letter_grade(avg)

    students.append([name, avg, grade])

for i in range(len(students)):
    for j in range(i + 1, len(students)):
        if (students[j][1] > students[i][1] or
            (students[j][1] == students[i][1] and
             students[j][0] < students[i][0])):

            students[i], students[j] = students[j], students[i]

            previous_avg = None
rank = 0

for i in range(len(students)):
    name = students[i][0]
    avg = students[i][1]
    grade = students[i][2]

    if avg != previous_avg:
        rank = i + 1

    print(str(rank) + ". " + name + " | " + format(avg, ".2f") + " | " + grade)

    previous_avg = avg

print("---")

total = 0
passed = 0
failed = 0

for student in students:
    total = total + student[1]

    if student[1] >= 60:
        passed = passed + 1
    else:
        failed = failed + 1

if n > 0:
    class_avg = round(total / n, 2)
else:
    class_avg = 0.00

print("Class average:", format(class_avg, ".2f"))

if n > 0:
    print("Highest:", students[0][0], "(" +
          format(students[0][1], ".2f") + ")")

print("Passed:", passed, "Failed:", failed)
