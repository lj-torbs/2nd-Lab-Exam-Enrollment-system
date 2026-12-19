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


def average(scores, drop_lowest=False):
    if len(scores) == 0:
        return 0.0

    total = 0
    new_scores = scores.copy()

    if drop_lowest == True and len(new_scores) > 1:
        lowest = min(new_scores)
        new_scores.remove(lowest)

    for score in new_scores:
        total = total + score

    return round(total / len(new_scores), 2)


def format_name(raw):
    parts = raw.split(",")

    last = " ".join(parts[0].split()).title()
    first = " ".join(parts[1].split()).title()

    return last + ", " + first

students = []

N = int(input())

for i in range(N):
    data = input()

    parts = data.split(";")

    name = format_name(parts[0])

    score_parts = parts[1].split(",")

    scores = []

    for score in score_parts:
        scores.append(int(score.strip()))

    avg = average(scores)

    students.append([name, avg])


for i in range(len(students)):
    for j in range(i + 1, len(students)):

        if students[i][1] < students[j][1]:
            students[i], students[j] = students[j], students[i]

        elif students[i][1] == students[j][1]:
            if students[i][0] > students[j][0]:
                students[i], students[j] = students[j], students[i]

rank = 0
previous = None

for i in range(len(students)):
    name = students[i][0]
    avg = students[i][1]

    if avg != previous:
        rank = i + 1

    grade = letter_grade(avg)

    print(f"{rank}. {name} | {avg:.2f} | {grade}")

    previous = avg

total = 0

for student in students:
    total = total + student[1]

if N > 0:
    class_avg = round(total / N, 2)
else:
    class_avg = 0.0

print("---")
print(f"Class average: {class_avg:.2f}")


if N > 0:
    highest = students[0]
    print(f"Highest: {highest[0]} ({highest[1]:.2f})")

passed = 0
failed = 0

for student in students:
    if student[1] >= 60:
        passed = passed + 1
    else:
        failed = failed + 1

print(f"Passed: {passed} Failed: {failed}")

