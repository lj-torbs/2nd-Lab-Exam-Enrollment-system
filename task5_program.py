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
    if not scores:
        return 0.0

    values = scores.copy()

    if drop_lowest and len(values) > 1:
        values.remove(min(values))

    return round(sum(values) / len(values), 2)


def format_name(raw):
    parts = raw.strip().split(",")

    last = " ".join(parts[0].split()).title()
    first = " ".join(parts[1].split()).title()

    return f"{last}, {first}"


def student_id(last, first, year, number):
    year_part = str(year)[-2:]
    initials = f"{last.strip()[0]}{first.strip()[0]}".upper()
    number_part = f"{int(number):04d}"

    return f"{year_part}-{initials}-{number_part}"


def rank_students(students):
    ranked = sorted(
        students,
        key=lambda s: (
            -average(s["scores"]),
            s["name"]
        )
    )
    return [s["name"] for s in ranked]


def honor_roll(students, minimum=90):
    qualified = [
        s["name"]
        for s in students
        if average(s["scores"]) >= minimum
    ]
    return sorted(qualified)


def group_by_section(students):
    sections = {}

    for s in students:
        sec = s["section"]

        if sec not in sections:
            sections[sec] = []

        sections[sec].append(s["name"])

    for sec in sections:
        sections[sec].sort()

    return sections


def section_averages(students):
    section_scores = {}

    for s in students:
        sec = s["section"]

        if sec not in section_scores:
            section_scores[sec] = []

        section_scores[sec].append(average(s["scores"]))

    return {
        sec: round(sum(avgs) / len(avgs), 2)
        for sec, avgs in section_scores.items()
    }


def most_improved(before, after):
    before_avg = {
        s["name"]: average(s["scores"])
        for s in before
    }

    gains = []

    for s in after:
        name = s["name"]
        after_avg = average(s["scores"])
        gain = round(after_avg - before_avg[name], 2)
        gains.append((name, gain))

    return min(gains, key=lambda item: (-item[1], item[0]))

n = int(input())

students = []

for i in range(n):
    line = input()
    name_part, score_part = line.split(";")

    name = format_name(name_part)

    scores = [
        int(score.strip())
        for score in score_part.split(",")
        if score.strip()
    ]

    students.append({
        "name": name,
        "scores": scores
    })


ranked_students = sorted(
    students,
    key=lambda s: (-average(s["scores"]), s["name"])
)


previous_average = None
rank = 0

for i, student in enumerate(ranked_students):
    avg = average(student["scores"])

    if avg != previous_average:
        rank = i + 1

    grade = letter_grade(avg)

    print(
        f"{rank}. {student['name']} | "
        f"{avg:.2f} | {grade}"
    )

    previous_average = avg


print("---")

if students:
    class_avg = round(
        sum(average(s["scores"]) for s in students) / len(students),
        2
    )

    top_student = ranked_students[0]
    top_average = average(top_student["scores"])

    passed = sum(
        1 for s in students
        if average(s["scores"]) >= 60
    )

    failed = len(students) - passed

    print(f"Class average: {class_avg:.2f}")
    print(f"Highest: {top_student['name']} ({top_average:.2f})")
    print(f"Passed: {passed} Failed: {failed}")
else:
    print("Class average: 0.00")
    print("Highest: None")
    print("Passed: 0 Failed: 0")
