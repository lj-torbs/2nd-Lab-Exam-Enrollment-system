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
from decimal import Decimal, ROUND_HALF_UP


def format_name(name: str) -> str:
    """Format 'last, first' with clean spacing and Title Case."""
    parts = [part.strip() for part in name.split(",", 1)]
    if len(parts) == 2:
        last = " ".join(parts[0].split()).title()
        first = " ".join(parts[1].split()).title()
        return f"{last}, {first}"
    return " ".join(name.split()).title()


def letter_grade(score: float) -> str:
    """Standard letter grade scale (verify against your task2_functions.py)."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def round_two_decimals(value: float) -> float:
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def main() -> None:
    first_line = input().strip()
    if not first_line:
        return

    n = int(first_line)
    students = []

    for _ in range(n):
        line = input().strip()
        if not line:
            continue

        name_part, scores_part = line.split(";", 1)
        clean_name = format_name(name_part)
        scores = [int(s.strip()) for s in scores_part.split(",") if s.strip()]
        avg = round_two_decimals(sum(scores) / len(scores)) if scores else 0.00
        grade = letter_grade(avg)

        students.append({
            "name": clean_name,
            "avg": avg,
            "grade": grade,
        })

   
    students.sort(key=lambda item: (-item["avg"], item["name"]))

    
    ranked = []
    for idx, student in enumerate(students):
        if idx == 0:
            rank = 1
        elif student["avg"] == students[idx - 1]["avg"]:
            rank = ranked[idx - 1][0]
        else:
            rank = idx + 1
        ranked.append((rank, student))

    for rank, student in ranked:
        print(f"{rank}. {student['name']} | {student['avg']:.2f} | {student['grade']}")

    print("---")

    if ranked:
        class_avg = round_two_decimals(
            sum(s["avg"] for _, s in ranked) / len(ranked)
        )
        top_student = ranked[0][1]
        passed_count = sum(1 for _, s in ranked if s["avg"] >= 60.00)
        failed_count = sum(1 for _, s in ranked if s["avg"] < 60.00)

        print(f"Class average: {class_avg:.2f}")
        print(f"Highest: {top_student['name']} ({top_student['avg']:.2f})")
        print(f"Passed: {passed_count} Failed: {failed_count}")
    else:
        print("Class average: 0.00")
        print("Passed: 0 Failed: 0")


if __name__ == "__main__":
    main()