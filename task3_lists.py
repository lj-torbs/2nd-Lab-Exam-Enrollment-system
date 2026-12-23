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


def get_average(student):
    return sum(student["scores"]) / len(student["scores"])


def rank_students(students):
    # sorted() makes a new list; the minus sign puts the best average first
    ranked = sorted(students, key=lambda s: (-get_average(s), s["name"]))
    return [s["name"] for s in ranked]


def honor_roll(students, minimum=90):
    return sorted(s["name"] for s in students if get_average(s) >= minimum)


def group_by_section(students):
    groups = {}
    for s in students:
        if s["section"] not in groups:
            groups[s["section"]] = []
        groups[s["section"]].append(s["name"])
    for names in groups.values():
        names.sort()
    return groups


def section_averages(students):
    averages = {}
    for s in students:
        if s["section"] not in averages:
            averages[s["section"]] = []
        averages[s["section"]].append(get_average(s))
    return {section: round(sum(a) / len(a), 2) for section, a in averages.items()}


def most_improved(before, after):
    old = {s["name"]: get_average(s) for s in before}
    gains = []
    for s in after:
        gain = round(get_average(s) - old[s["name"]], 2)
        gains.append((s["name"], gain))
    # biggest gain first; a tie goes to the name that comes first A to Z
    return min(gains, key=lambda g: (-g[1], g[0]))