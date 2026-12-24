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


def average(scores):
    if len(scores) == 0:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def format_name(raw):
    last, first = raw.split(",")
    last = " ".join(last.split()).title()
    first = " ".join(first.split()).title()
    return last + ", " + first


n = int(input())
students = []

for i in range(n):
    name_part, score_part = input().split(";")

    scores = []
    for s in score_part.split(","):
        if s.strip() != "":
            scores.append(int(s))

    name = format_name(name_part)
    avg = average(scores)
   
    students.append((-avg, name))

students.sort()

rank = 0
previous = None
total = 0
passed = 0

for i in range(len(students)):
    avg = -students[i][0]
    name = students[i][1]

    
    if avg != previous:
        rank = i + 1
        previous = avg

    print(f"{rank}. {name} | {avg:.2f} | {letter_grade(avg)}")

    total = total + avg
    if avg >= 60:
        passed = passed + 1

print("---")


if n > 0:
    print(f"Class average: {total / n:.2f}")
    print(f"Highest: {students[0][1]} ({-students[0][0]:.2f})")

print(f"Passed: {passed} Failed: {n - passed}")