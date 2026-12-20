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
    last, first = raw.split(",", 1)
    clean_last = " ".join(last.split()).title()
    clean_first = " ".join(first.split()).title()
    return f"{clean_last}, {clean_first}"

n = int(input().strip())

students = []
for _ in range(n):
    line = input().strip()
    raw_name, raw_scores = line.split(";", 1)
    name = format_name(raw_name)

    scores = []
    for part in raw_scores.split(","):
        if part.strip() != "":
            scores.append(int(part.strip()))

    avg = round(sum(scores) / len(scores), 2) if scores else 0.0
    grade = letter_grade(avg)
    students.append((-avg, name, avg, grade))

students.sort()

rank = 0
prev_avg = None
total_avg = 0.0
passed = 0
failed = 0

for i in range(len(students)):
    neg_avg, name, avg, grade = students[i]
    if avg != prev_avg:
        rank = i + 1
        prev_avg = avg

    print(f"{rank}. {name} | {avg:.2f} | {grade}")

    total_avg = total_avg + avg
    if avg >= 60.00:
        passed = passed + 1
    else:
        failed = failed + 1

print("---")
if len(students) > 0:
    class_avg = round(total_avg / len(students), 2)
    top_name = students[0][1]
    top_avg = students[0][2]
    print(f"Class average: {class_avg:.2f}")
    print(f"Highest: {top_name} ({top_avg:.2f})")
else:
    print("Class average: 0.00")
    print("Highest: None (0.00)")

print(f"Passed: {passed} Failed: {failed}")
