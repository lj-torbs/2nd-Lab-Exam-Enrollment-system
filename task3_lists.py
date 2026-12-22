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
        key=lambda s: (
            -(sum(s["scores"]) / len(s["scores"]) if len(s["scores"]) > 0 else 0.0),
            s["name"],
        ),
    )
    names = []
    for s in ordered:
        names.append(s["name"])
    return names
    pass


def honor_roll(students, minimum=90):
    names = []
    for s in students:
        scores = s["scores"]
        avg = sum(scores) / len(scores) if len(scores) > 0 else 0.0
        if avg >= minimum:
            names.append(s["name"])
    names.sort()
    return names
    pass


def group_by_section(students):
    grouped = {}
    for s in students:
        sec = s["section"]
        if sec not in grouped:
            grouped[sec] = []
        grouped[sec].append(s["name"])
    for sec in grouped:
        grouped[sec].sort()
    return grouped
    pass


def section_averages(students):
    totals = {}
    for s in students:
        sec = s["section"]
        scores = s["scores"]
        avg = sum(scores) / len(scores) if len(scores) > 0 else 0.0
        if sec not in totals:
            totals[sec] = []
        totals[sec].append(avg)

    averages = {}
    for sec in totals:
        avgs = totals[sec]
        averages[sec] = round(sum(avgs) / len(avgs), 2)
    return averages
    pass


def most_improved(before, after):
    before_avgs = {}
    for s in before:
        scores = s["scores"]
        before_avgs[s["name"]] = sum(scores) / len(scores) if len(scores) > 0 else 0.0

    best_name = None
    best_gain = None
    for s in after:
        name = s["name"]
        scores = s["scores"]
        after_avg = sum(scores) / len(scores) if len(scores) > 0 else 0.0
        gain = round(after_avg - before_avgs[name], 2)
        if best_gain is None or gain > best_gain or (gain == best_gain and name < best_name):
            best_name = name
            best_gain = gain
    return (best_name, best_gain)
    pass
