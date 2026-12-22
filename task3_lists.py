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

def _student_avg(student):
    scores = student.get("scores", [])
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


def rank_students(students):
    ordered = sorted(
        students,
        key=lambda s: (-_student_avg(s), s["name"]),
    )
    return [s["name"] for s in ordered]
    pass


def honor_roll(students, minimum=90):
    names = [
        s["name"]
        for s in students
        if _student_avg(s) >= minimum
    ]
    return sorted(names)
    pass


def group_by_section(students):
    grouped = {}
    for s in students:
        sec = s["section"]
        grouped.setdefault(sec, []).append(s["name"])
    for sec in grouped:
        grouped[sec].sort()
    return grouped
    pass


def section_averages(students):
    avgs_by_section = {}
    for s in students:
        sec = s["section"]
        avgs_by_section.setdefault(sec, []).append(_student_avg(s))
    return {
        sec: round(sum(vals) / len(vals), 2)
        for sec, vals in avgs_by_section.items()
    }
    pass


def most_improved(before, after):
    before_avg = {s["name"]: _student_avg(s) for s in before}
    after_avg = {s["name"]: _student_avg(s) for s in after}

    best_name = None
    best_gain = None

    for name in sorted(after_avg):
        if name not in before_avg:
            continue
        gain = round(after_avg[name] - before_avg[name], 2)
        if best_gain is None or gain > best_gain:
            best_gain = gain
            best_name = name

    if best_name is None:
        return None
    return (best_name, best_gain)
    pass
