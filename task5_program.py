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

def main():
    n = int(input())
    students = []

    for i in range(n):
        line = input()

        name_part, score_part = line.split(";")

        name = format_name(name_part)

        scores = [int(score.strip()) for score in score_part.split(",")]

        avg = round(sum(scores) / len(scores), 2)

        students.append({
            "name": name,
            "scores": scores,
            "average": avg
        })

    students.sort(key=lambda student: (
        -student["average"],
        student["name"]
    ))

    previous_avg = None
    current_rank = 0

    for i, student in enumerate(students):
        avg = student["average"]

        if avg != previous_avg:
            current_rank = i + 1

        print(
            f"{current_rank}. {student['name']} | "
            f"{avg:.2f} | {letter_grade(avg)}"
        )

        previous_avg = avg

    print("---")

    if students:
        class_avg = round(
            sum(student["average"] for student in students) / len(students),
            2
        )

        top = students[0]

        print(f"Class average: {class_avg:.2f}")
        print(f"Highest: {top['name']} ({top['average']:.2f})")
    else:
        print("Class average: 0.00")

    passed = sum(1 for student in students if student["average"] >= 60.00)
    failed = len(students) - passed

    print(f"Passed: {passed} Failed: {failed}")


if __name__ == "__main__":
    main()

