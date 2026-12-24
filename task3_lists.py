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


def _student_avg(scores):
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


def rank_students(students):
    ranked = sorted(
        students,
        key=lambda s: (-_student_avg(s["scores"]), s["name"])
    )
    return [s["name"] for s in ranked]


def honor_roll(students, minimum=90):
    names = [
        s["name"] for s in students
        if _student_avg(s["scores"]) >= minimum
    ]
    return sorted(names)


def group_by_section(students):
    groups = {}
    for s in students:
        section = s["section"]
        groups.setdefault(section, []).append(s["name"])
    return {section: sorted(names) for section, names in groups.items()}


def section_averages(students):
    section_avgs = {}
    for s in students:
        section = s["section"]
        section_avgs.setdefault(section, []).append(_student_avg(s["scores"]))
    return {
        section: round(sum(avgs) / len(avgs), 2)
        for section, avgs in section_avgs.items()
    }


def most_improved(before, after):
    if not before or not after:
        return None

    before_map = {s["name"]: _student_avg(s["scores"]) for s in before}
    improvements = []
    for s in after:
        name = s["name"]
        gain = round(_student_avg(s["scores"]) - before_map[name], 2)
        improvements.append((name, gain))

    improvements.sort(key=lambda item: (-item[1], item[0]))
    return improvements[0]