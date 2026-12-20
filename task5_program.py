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
    parts = raw.strip().split(",")

    last = parts[0].strip().title()
    first = parts[1].strip().title()

    return last + ", " + first

N = int(input())

students = []

for i in range(N):
    line = input()

    name_part, score_part = line.split(";")

    name = format_name(name_part)

    scores = [int(score.strip()) for score in score_part.split(",")]

    avg = round(sum(scores) / len(scores), 2)

    students.append({
        "name": name,
        "scores": scores,
        "average": avg,
        "grade": letter_grade(avg)
    })

students.sort(key=lambda x: (-x["average"], x["name"]))

previous_average = None
rank = 0

for i in range(len(students)):
    current_average = students[i]["average"]

    if current_average != previous_average:
        rank = i + 1

    print(
        str(rank) + ". " +
        students[i]["name"] + " | " +
        format(current_average, ".2f") + " | " +
        students[i]["grade"]
    )

    previous_average = current_average

    print("---")

    total = 0

    for student in students:
        total += student["average"]

        if N > 0:
            clas_average = round(total / N, 2)
        else: 
            class_average = 0.0

        print("Class average:", format(class_average, ".2f"))


        if N > 0:
            top_student = students[0]

            print(
                "Highes: " +
                top_student["name"] + 
                " (" + format(top_student["average"], ".2f") + ")"
            )

        passed = 0
        failed = 0

        for student in students:
            if student["average"] >= 60.0:
                passed += 1
            else:
                failed += 1

        print("Passed:", passed, "Failed:", failed)
