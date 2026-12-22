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
    last, first = raw.split(",")
    last = " ".join(last.split()).title()
    first = " ".join(first.split()).title()
    return last + ", " + first


n = int(input())
students = []

for i in range(n):
    raw_name, raw_scores = input().split(";")

    scores = []
    for score in raw_scores.split(","):
        if score.strip() != "":
            scores.append(int(score))

    if len(scores) == 0:
        average = 0.0
    else:
        average = round(sum(scores) / len(scores), 2)

    # negative average puts the best first, while names still go A to Z
    students.append((-average, format_name(raw_name)))

students.sort()

total = 0
passed = 0
rank = 0
previous = None

for i in range(len(students)):
    average = -students[i][0]
    name = students[i][1]

    if average != previous:  # equal averages keep the same rank
        rank = i + 1
    previous = average

    print(f"{rank}. {name} | {average:.2f} | {letter_grade(average)}")

    total = total + average
    if average >= 60:
        passed = passed + 1

print("---")

if n > 0:
    print(f"Class average: {total / n:.2f}")
    print(f"Highest: {students[0][1]} ({-students[0][0]:.2f})")
else:
    print("Class average: 0.00")

print(f"Passed: {passed} Failed: {n - passed}")