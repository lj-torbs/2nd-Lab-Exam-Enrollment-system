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
    last, first = raw.split(",", 1)
    clean_last = " ".join(last.split()).title()
    clean_first = " ".join(first.split()).title()
    return f"{clean_last}, {clean_first}"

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

n = int(input())
students = []

for _ in range(n):
    line = input()
    name_part, scores_part = line.split(";", 1)
    name = format_name(name_part)
    scores = [int(s) for s in scores_part.split(",")]
    avg = round(sum(scores) / len(scores), 2)
    students.append((name, avg))


students.sort(key=lambda item: (-item[1], item[0]))

current_rank = 1
for i, (name, avg) in enumerate(students):
    if i > 0 and avg < students[i - 1][1]:
        current_rank = i + 1
    grade = letter_grade(avg)
    print(f"{current_rank}. {name} | {avg:.2f} | {grade}")

print("---")

class_avg = round(sum(avg for _, avg in students) / len(students), 2)
print(f"Class average: {class_avg:.2f}")

top_name, top_avg = students[0]
print(f"Highest: {top_name} ({top_avg:.2f})")

passed = sum(1 for _, avg in students if avg >= 60.0)
failed = len(students) - passed
print(f"Passed: {passed} Failed: {failed}")