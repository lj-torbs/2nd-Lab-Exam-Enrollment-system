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
    def sort_key(student):
        avg = sum(student["scores"]) / len(student["scores"])
        return (-avg, student["name"])

    ranked = sorted(students, key=sort_key)
    return [student["name"] for student in ranked]


def honor_roll(students, minimum=90):
    names = []
    for student in students:
        avg = sum(student["scores"]) / len(student["scores"])
        if avg >= minimum:
            names.append(student["name"])
    return sorted(names)


def group_by_section(students):
    groups = {}
    for student in students:
        sec = student["section"]
        if sec not in groups:
            groups[sec] = []
        groups[sec].append(student["name"])

    for sec in groups:
        groups[sec].sort()
    return groups


def section_averages(students):
    totals = {}
    for student in students:
        sec = student["section"]
        avg = sum(student["scores"]) / len(student["scores"])
        if sec not in totals:
            totals[sec] = []
        totals[sec].append(avg)

    return {sec: round(sum(avgs) / len(avgs), 2) for sec, avgs in totals.items()}


def most_improved(before, after):
    before_avgs = {
        s["name"]: sum(s["scores"]) / len(s["scores"]) for s in before
    }

    best_name = None
    best_gain = None
    for s in after:
        name = s["name"]
        after_avg = sum(s["scores"]) / len(s["scores"])
        gain = round(after_avg - before_avgs[name], 2)
        if best_name is None or gain > best_gain or (gain == best_gain and name < best_name):
            best_name = name
            best_gain = gain

    return (best_name, best_gain)
