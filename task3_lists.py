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
    ranked = []

    for student in students:
        scores = student["scores"]

        if len(scores) == 0:
            avg = 0
        else:
            avg = sum(scores) / len(scores)

        ranked.append((student["name"], avg))

    ranked.sort(key=lambda x: (-x[1], x[0]))

    return [name for name, avg in ranked]


def honor_roll(students, minimum=90):
    honor = []

    for student in students:
        scores = student["scores"]

        if len(scores) == 0:
            avg = 0
        else:
            avg = sum(scores) / len(scores)

        if avg >= minimum:
            honor.append(student["name"])

    return sorted(honor)


def group_by_section(students):
    groups = {}

    for student in students:
        section = student["section"]
        name = student["name"]

        if section not in groups:
            groups[section] = []

        groups[section].append(name)

    for section in groups:
        groups[section].sort()

    return groups


def section_averages(students):
    sections = {}

    for student in students:
        section = student["section"]
        scores = student["scores"]

        if len(scores) == 0:
            avg = 0
        else:
            avg = sum(scores) / len(scores)

        if section not in sections:
            sections[section] = []

        sections[section].append(avg)

    result = {}

    for section, averages in sections.items():
        result[section] = round(
            sum(averages) / len(averages), 2
        )

    return result


def most_improved(before, after):
    before_averages = {}

    for student in before:
        scores = student["scores"]

        if len(scores) == 0:
            avg = 0
        else:
            avg = sum(scores) / len(scores)

        before_averages[student["name"]] = avg

    improvements = []

    for student in after:
        scores = student["scores"]

        if len(scores) == 0:
            avg = 0
        else:
            avg = sum(scores) / len(scores)

        gain = round(avg - before_averages[student["name"]], 2)

        improvements.append((student["name"], gain))

    improvements.sort(key=lambda x: (-x[1], x[0]))

    return improvements[0]
