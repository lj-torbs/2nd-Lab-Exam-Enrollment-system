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
    rank_list = []
    for s in students:
        avg = sum(s["scores"]) / len(s["scores"])
        rank_list.append((-avg, s["name"]))
    rank_list.sort()
    names = []
    for item in rank_list:
        names.append(item[1])
    return names
    pass


def honor_roll(students, minimum=90):
    names = []
    for s in students:
        avg = sum(s["scores"]) / len(s["scores"])
        if avg >= minimum:
            names.append(s["name"])
    names.sort()
    return names
    pass


def group_by_section(students):
    groups = {}
    for s in students:
        sec = s["section"]
        if sec not in groups:
            groups[sec] = []
        groups[sec].append(s["name"])
    for sec in groups:
        groups[sec].sort()
    return groups
    pass


def section_averages(students):
    totals = {}
    counts = {}
    for s in students:
        sec = s["section"]
        avg = sum(s["scores"]) / len(s["scores"])
        if sec not in totals:
            totals[sec] = 0.0
            counts[sec] = 0
        totals[sec] = totals[sec] + avg
        counts[sec] = counts[sec] + 1
    result = {}
    for sec in totals:
        result[sec] = round(totals[sec] / counts[sec], 2)
    return result
    pass


def most_improved(before, after):
    if not before or not after:
        return None
    before_avg = {}
    for s in before:
        before_avg[s["name"]] = sum(s["scores"]) / len(s["scores"])
    best_name = None
    best_gain = None
    for s in after:
        name = s["name"]
        after_avg = sum(s["scores"]) / len(s["scores"])
        gain = round(after_avg - before_avg[name], 2)
        if best_gain is None or gain > best_gain or (gain == best_gain and name < best_name):
            best_gain = gain
            best_name = name
    return(best_name, best_gain)
    pass
