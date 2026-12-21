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
    # TODO
    ranked = sorted(
        students,
        key=lambda student: (
            -sum(student["scores"]) / len(student["scores"]),
            student["name"],
        )
    )

    return [student["name"] for student in ranked]
    pass


def honor_roll(students, minimum=90):
    # TODO
    names = []

    for student in students:
        scores = student["scores"]

        if len(scores) > 0:
            avg = sum(scores) / len(scores)

            if avg >= minimum:
                names.append(student["name"])

    return sorted(names)
    pass


def group_by_section(students):
    # TODO
    sections = {}

    for student in students:
        section = student["section"]
        name = student["name"]

        if section not in sections:
            sections[section] = []

        sections[section].append(name)

    for section in sections:
        sections[section].sort()

    return sections    
    pass


def section_averages(students):
    # TODO
    sections = {}

    for student in students:
        section = student["section"]
        scores = student["scores"]

        if len(scores) > 0:
            avg = sum(scores) / len(scores)

            if section not in sections:
                sections[section] = []

            sections[section].append(avg)

    result = {}

    for section in sections:
        result[section] = round(
            sum(sections[section]) / len(sections[section]), 2
        )
    
    return result
    pass


def most_improved(before, after):
    # TODO
    improvements = []

    for old_student in before:
        for new_student in after:
            if old_student["name"] == new_student["name"]:
                old_avg = sum(old_student["scores"]) / len(old_student["scores"])
                new_avg = sum(new_student["scores"]) / len(new_student["scores"])
                
                gain = round(new_avg - old_avg, 2)

                improvements.append((old_student["name"], gain))
                break

    improvements.sort(key=lambda student: (-student[1], student[0]))

    return improvements[0]
    pass
