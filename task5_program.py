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
    parts = raw.split(",")

    last = " ".join(parts[0].strip().title().split())
    first = " ".join(parts[1].strip().title().split())

    return last + ", " + first


def average(scores, drop_lowest=False):
    if len(scores) == 0:
        return 0.0

    new_scores = scores.copy()

    if drop_lowest and len(new_scores) > 1:
        new_scores.remove(min(new_scores))

    return round(sum(new_scores) / len(new_scores), 2)


n = int(input())
students = []

for i in range(n):
    line = input()

    name_part, score_part = line.split(";")

    name = format_name(name_part)
    scores = [int(x.strip()) for x in score_part.split(",") if x.strip()]

    avg = average(scores)

    students.append((name, avg))


students.sort(key=lambda s: (-s[1], s[0]))

previous = None

for i, (name, avg) in enumerate(students, 1):
    if avg != previous:
        rank = i

    print(f"{rank}. {name} | {avg:.2f} | {letter_grade(avg)}")

    previous = avg


print("---")

if n > 0:
    class_avg = sum(avg for name, avg in students) / n
else:
    class_avg = 0.0

print(f"Class average: {class_avg:.2f}")


if students:
    print(f"Highest: {students[0][0]} ({students[0][1]:.2f})")
else:
    print("Highest: none")


passed = 0

for name, avg in students:
    if avg >= 60:
        passed += 1

failed = n - passed

print(f"Passed: {passed} Failed: {failed}")