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


def _student_average(student):
    scores = student["scores"]
    return sum(scores) / len(scores) if scores else 0.0


def rank_students(students):
    ranked = sorted(students, key=lambda s: (-_student_average(s), s["name"]))
    return [student["name"] for student in ranked]


def honor_roll(students, minimum=90):
    return sorted(s["name"] for s in students if _student_average(s) >= minimum)


def group_by_section(students):
    sections = {}
    for student in students:
        section = student["section"]
        sections.setdefault(section, []).append(student["name"])
    for names in sections.values():
        names.sort()
    return sections


def section_averages(students):
    sections = {}
    for student in students:
        section = student["section"]
        sections.setdefault(section, []).append(_student_average(student))

    averages = {}
    for section, scores in sections.items():
        averages[section] = round(sum(scores) / len(scores), 2)
    return averages


def most_improved(before, after):
    previous = {s["name"]: _student_average(s) for s in before}
    gains = {}
    for student in after:
        name = student["name"]
        gains[name] = round(_student_average(student) - previous[name], 2)

    best = min(gains, key=lambda name: (-gains[name], name))
    return best, gains[best]
