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
    # TODO
    pass
    ordered = sorted(students, key=lambda s: (-_avg(s), s["name"]))
    return [s["name"] for s in ordered]


def honor_roll(students, minimum=90):
    # TODO
    pass
    names = [s["name"] for s in students if _avg(s) >= minimum]
    return sorted(names)


def group_by_section(students):
    # TODO
    pass
    groups = {}
    for s in students:
        groups.setdefault(s["section"], []).append(s["name"])
    return {
        section: sorted(groups[section])
        for section in sorted(groups)
    }
    

def section_averages(students):
    # TODO
    pass
    groups = {}
    for s in students:
        groups.setdefault(s["section"], []).append(_avg(s))
    return {
        section: round(sum(averages) / len(averages), 2)
        for section, averages in groups.items()
    }


def most_improved(before, after):
    # TODO
    pass
    before_map = {s["name"]: _avg(s) for s in before}
    best_name = None
    best_gain = None
    for s in after:
        gain = round(_avg(s) - before_map[s["name"]], 2)
        if (
            best_gain is None
            or gain > best_gain
            or (gain == best_gain and s["name"] < best_name)
        ):
            best_name = s ["name"]
            best_gain = gain
    return best_name, best_gain
