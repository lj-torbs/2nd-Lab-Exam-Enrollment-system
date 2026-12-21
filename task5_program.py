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


def format_name(raw):
    last, first = raw.split(",", 1)
    last = " ".join(last.split()).title()
    first = " ".join(first.split()).title()
    return f"{last}, {first}"


def main():
    count = int(input())
    students = []
    for _ in range(count):
        raw_name, raw_scores = input().split(";", 1)
        scores = [int(score) for score in raw_scores.split(",") if score.strip()]
        avg = round(sum(scores) / len(scores), 2) if scores else 0.0
        students.append((format_name(raw_name), avg))

    students.sort(key=lambda student: (-student[1], student[0]))
    previous_avg = None
    passed = 0
    total = 0
    for position, (name, avg) in enumerate(students, start=1):
        if avg != previous_avg:
            rank = position
            previous_avg = avg
        print(f"{rank}. {name} | {avg:.2f} | {letter_grade(avg)}")
        total += avg
        if avg >= 60:
            passed += 1

    class_avg = total / count if count else 0.0
    print("---")
    print(f"Class average: {class_avg:.2f}")
    if students:
        top_name, top_avg = students[0]
        print(f"Highest: {top_name} ({top_avg:.2f})")
    else:
        print("Highest: N/A")
    print(f"Passed: {passed} Failed: {count - passed}")


if __name__ == "__main__":
    main()
