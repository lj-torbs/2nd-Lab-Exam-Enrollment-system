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
    ranked_students = sorted(students, key=lambda student: sum(student["scores"]) / len(student["scores"]), reverse=True)
    return [student["name"] for student in ranked_students]
    pass


def honor_roll(students, minimum=90):
    ranked_students = sorted(students, key=lambda student: sum(student["scores"]) / len(student["scores"]), reverse=True)
    return [student["name"] for student in ranked_students if sum(student["scores"]) / len(student["scores"]) >= minimum]

def group_by_section(students):
    grouped = {}
    for student in students:
        section = student["section"]
        name = student["name"]
        if section not in grouped:
            grouped[section] = []
        grouped[section].append(name)
    pass


def section_averages(students):
    averages = {}
    for student in students:
        section = student["section"]
        avg = sum(student["scores"]) / len(student["scores"])
        if section not in averages:
            averages[section] = []
        averages[section].append(avg)
    for section in averages:
        averages[section] = round(sum(averages[section]) / len(averages[section]), 2)
    return averages
    pass


def most_improved(before, after):
    old = {student["name"]: sum(student["scores"]) / len(student["scores"]) for student in before}
    new = {student["name"]: sum(student["scores"]) / len(student["scores"]) for student in after}
    improvements = {name: round(new[name] - old[name], 2) for name in old}
    max_gain = max(improvements.values())
    best_students = [name for name, gain in improvements.items() if gain == max_gain]
    return (min(best_students), max_gain)
    pass
