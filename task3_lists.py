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
    ordered = sorted(
        students,
        key = lambda s: (-(sum(s["scores"]) / max(len(s["scores"]), 1)), s["name"]),)
    return [s["name"] for s in ordered]


def honor_roll(students, minimum=90):
    names = []
    for s in students:
        avg = sum(s["scores"]) / max(len(s["scores"]), 1)
        if avg >= minimum:
            names.append(s["name"])
    return sorted(names)


def group_by_section(students):
    groups = {}
    for s in students:
        groups.setdefault(s["section"], []).append(s["name"])
    for section in groups:
        groups[section].sort()
    return groups

def section_averages(students):
    totals = {}
    for s in students:
        avg = sum(s["scores"]) / max(len(s["scores"]), 1)
        totals.setdefault(s["section"], []).append(avg)
    return {sec: round(sum(a) / len(a), 2) for sec, a in totals.items()}


def most_improved(before, after):
    old = {s["name"]: sum(s["scores"]) / max(len(s["scores"]), 1) for s in before}
    best = None
    for s in after:
        new_avg = sum(s["scores"]) / max(len(s["scores"]), 1)
        gain = round(new_avg - old[s["name"]], 2)
        if best is None or gain > best[1] or (gain == best[1] and s["name"] < best[0]):
            best = (s["name"], gain)
    return best