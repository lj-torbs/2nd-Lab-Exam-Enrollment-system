# Task 3: Lists and dictionaries (15 points)
#
# A student is a dictionary like this:
#     {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]}
# A student's average is the sum of their scores divided by how many scores they have
# (do not round it until the function says so).
#
# Write the five functions below. Keep the names and parameters. RETURN the answer, do not print.
# Do NOT change the lists or dictionaries that are passed in (copy first if you need to sort).
# Do not call input() in this file.
#
# 1. rank_students(students)
#      List of names, best average first. If two averages are equal, sort those names A to Z.
#
# 2. honor_roll(students, minimum=90)
#      List of names (A to Z) of students whose average is at least `minimum`.
#
# 3. group_by_section(students)
#      Dictionary: section -> list of names in that section (A to Z).
#      Example: {"9A": ["Ana Lim", "Cara Diaz"], "9B": ["Ben Cruz"]}
#
# 4. section_averages(students)
#      Dictionary: section -> the average of that section's students' averages, rounded to 2 decimals.
#
# 5. most_improved(before, after)
#      `before` and `after` are two lists with the same students (same names, different scores).
#      Find who gained the most: gain = after average - before average, rounded to 2 decimals.
#      Return a tuple (name, gain). If two students have the same gain, return the name that comes first A to Z.


def rank_students(students):
    return sorted(
        students,
        key=lambda s: (-sum(s["scores"]) / len(s["scores"]), s["name"])
    )


def honor_roll(students, minimum=90):
    return sorted([
        s["name"] for s in students
        if sum(s["scores"]) / len(s["scores"]) >= minimum
    ])


def group_by_section(students):
    result = {}

    for s in students:
        section = s["section"]

        if section not in result:
            result[section] = []

        result[section].append(s["name"])

    for section in result:
        result[section].sort()

    return result


def section_averages(students):
    result = {}
    counts = {}

    for s in students:
        section = s["section"]
        average = sum(s["scores"]) / len(s["scores"])

        if section not in result:
            result[section] = 0
            counts[section] = 0

        result[section] += average
        counts[section] += 1

    for section in result:
        result[section] = round(result[section] / counts[section], 2)

    return result


def most_improved(before, after):
    improvements = []

    for student in before:
        name = student["name"]

        before_avg = sum(student["scores"]) / len(student["scores"])

        after_student = next(
            s for s in after if s["name"] == name
        )

        after_avg = sum(after_student["scores"]) / len(after_student["scores"])

        gain = round(after_avg - before_avg, 2)

        improvements.append((name, gain))

    return sorted(improvements, key=lambda x: (-x[1], x[0]))[0]