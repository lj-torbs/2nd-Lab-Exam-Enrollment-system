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


def student_avg(student):
    scores = student["scores"]

    if len(scores) == 0:
        return 0.0

    return sum(scores) / len(scores)

def rank_students(students):
    # TODO
    ranked = sorted(students, key=lambda s: (-student_avg(s), s["name"]))

    return [s["name"] for s in ranked]

    pass



def honor_roll(students, minimum=90):
    # TODO
    names = []

    for s in students:
        if student_avg(s) >= minimum:
            names.append(s["name"])

    return sorted(names)
    pass


def group_by_section(students):
    # TODO
    groups = {}

    for s in students:
        section = s["section"]

        if section not in groups:
            groups[section] = []

        groups[section].append(s["name"])

    for section in groups:
        groups[section].sort()

    return groups
    pass


def section_averages(students):
    # TODO
    groups = {}

    for s in students:
        section = s["section"]

        if section not in groups:
            groups[section] = []

        groups[section].append(student_avg(s))

    result = {}

    for section in groups:
        result[section] = round(
            sum(groups[section]) / len(groups[section]), 2
        )

    return result
    pass


def most_improved(before, after):
    # TODO
    old = {}

    for s in before:
        old[s["name"]] = student_avg(s)

    gains = []

    for s in after:
        gain = round(student_avg(s) - old[s["name"]], 2)
        gains.append((s["name"], gain))

    if len(gains) == 0:
        return (None, 0.0)

    gains.sort(key=lambda x: (-x[1], x[0]))

    return gains[0]
    pass
