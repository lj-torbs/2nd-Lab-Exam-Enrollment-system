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


def _avg(student):
    return sum(student["scores"]) / len(student["scores"])


def rank_students(students):
    ordered = sorted(students, key=lambda s: (-_avg(s), s["name"]))
    return [s["name"] for s in ordered]


def honor_roll(students, minimum=90):
    return sorted(s["name"] for s in students if _avg(s) >= minimum)


def group_by_section(students):
    group = {}
    for s in students:
        group.setdefault(s["section"], []).append(s["name"])
    for names in group.values():
        names.sort()
    return group


def section_averages(students):
    group = {}
    for s in students:
        group.setdefault(s["section"], []).append(_avg(s))
    return {section : round(sum(avgs) / len(avgs), 2) for section, avgs in group.items()}


def most_improved(before, after):
    old = {s["name"]: _avg(s) for s in before}
    gains = [(s["name"], round(_avg(s) - old[s["name"]], 2)) for s in after]
    return min(gains, key=lambda g: (-g[1], g[0]))

if __name__ == "__main__":
    students_before = [
        {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
        {"name": "Ben Cruz", "section": "9B", "scores": [80, 85, 90]},
        {"name": "Cara Diaz", "section": "9A", "scores": [70, 75, 80]},
    ]
    students_after = [
        {"name": "Ana Lim", "section": "9A", "scores": [95, 100, 100]},
        {"name": "Ben Cruz", "section": "9B", "scores": [85, 90, 95]},
        {"name": "Cara Diaz", "section": "9A", "scores": [80, 85, 90]},
    ]
    print(rank_students(students_after))
    print(honor_roll(students_after))
    print(group_by_section(students_after))
    print(section_averages(students_after))
    print(most_improved(students_before, students_after))
