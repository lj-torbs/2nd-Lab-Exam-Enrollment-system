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
        avg = sum(scores) / len(scores)
        ranked.append((student["name"], avg))

    ranked.sort(key=lambda x: (-x[1], x[0]))

    return [student[0] for student in ranked]


def honor_roll(students, minimum=90):
    honor_students = []

    for student in students:
        scores = student["scores"]
        avg = sum(scores) / len(scores)
        if avg >= minimum:
            honor_students.append(student["name"])

    honor_students.sort()

    return honor_students

def group_by_section(students):
    section_dict = {}

    for student in students:
        section = student["section"]
        name = student["name"]

        if section not in section_dict:
            section_dict[section] = []

        section_dict[section].append(name)

    for names in section_dict.values():
        names.sort()

    return section_dict


def section_averages(students):
    section_totals = {}
    section_counts = {}

    for student in students:
        section = student["section"]
        scores = student["scores"]
        avg = sum(scores) / len(scores)

        if section not in section_totals:
            section_totals[section] = 0
            section_counts[section] = 0

        section_totals[section] += avg
        section_counts[section] += 1

    section_averages_dict = {}
    for section in section_totals:
        average = round(section_totals[section] / section_counts[section], 2)
        section_averages_dict[section] = average

    return section_averages_dict


def most_improved(before, after):
    gains = {}

    for before_student in before:
        name = before_student["name"]
        before_scores = before_student["scores"]
        before_avg = sum(before_scores) / len(before_scores)

        after_student = next(student for student in after if student["name"] == name)
        after_scores = after_student["scores"]
        after_avg = sum(after_scores) / len(after_scores)

        gain = round(after_avg - before_avg, 2)
        gains[name] = gain

    max_gain = max(gains.values())

    best_name = sorted(
        name for name in gains if gains[name] == max_gain
    )[0]

    return (best_name, max_gain)