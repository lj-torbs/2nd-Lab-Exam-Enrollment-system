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
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def format_name(raw):
    # Remove extra spaces and split by comma
    parts = raw.strip().split(',')
    last_name = parts[0].strip()
    first_name = parts[1].strip() if len(parts) > 1 else ""

    # Convert to title case
    last_name = last_name.title()
    first_name = first_name.title()

    # Return formatted name
    return f"{last_name}, {first_name}"

n = int(input())
students = []
for _ in range(n):
    line = input().strip()
    name_part, scores_part = line.split(';')
    name = format_name(name_part)
    scores = [int(score.strip()) for score in scores_part.split(',')]
    average_score = round(sum(scores) / len(scores), 2)
    students.append((name, average_score))

students.sort(key=lambda x: (-x[1], x[0]))
total_average = round(sum(avg for _, avg in students) / len(students), 2)
passed_count = sum(1 for _, avg in students if avg >= 60)
ranked_students = []
current_rank = 1
previous_average = None
for i, (name, avg) in enumerate(students):
    if avg != previous_average:
        current_rank = i + 1
    ranked_students.append((current_rank, name, avg))
    previous_average = avg
    print(f"{current_rank}. {name} | {avg:.2f} | {letter_grade(avg)}")

print("---")
print(f"Class average: {total_average:.2f}")
print(f"Highest: {ranked_students[0][1]} ({ranked_students[0][2]:.2f})")
failed_count = len(students) - passed_count
print(f"Passed: {passed_count} Failed: {failed_count}")


