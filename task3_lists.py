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


def compute_average(student):
    scores = student["scores"]
    return sum(scores) / len(scores)


def rank_students(students):
    remaining = students.copy()
    ranking = []

    while len(remaining) > 0:
        best = remaining[0]
        for s in remaining:
            if compute_average(s) > compute_average(best):
                best = s
            elif compute_average(s) == compute_average(best) and s["name"] < best["name"]:
                best = s
        ranking.append(best["name"])
        remaining.remove(best)

    return ranking


def honor_roll(students, minimum=90):
    passed = [s["name"] for s in students if compute_average(s) >= minimum]
    return sorted(passed)


def group_by_section(students):
    result = {}
    for s in students:
        if s["section"] in result:
            result[s["section"]].append(s["name"])
        else:
            result[s["section"]] = [s["name"]]

    for names in result.values():
        names.sort()
    return result


def section_averages(students):
    totals = {}
    counts = {}
    for s in students:
        section = s["section"]
        totals[section] = totals.get(section, 0) + compute_average(s)
        counts[section] = counts.get(section, 0) + 1

    result = {}
    for section in totals:
        result[section] = round(totals[section] / counts[section], 2)
    return result


def most_improved(before, after):
    old_averages = {}
    for s in before:
        old_averages[s["name"]] = compute_average(s)

    winner = None
    top_gain = 0
    for s in after:
        name = s["name"]
        gain = round(compute_average(s) - old_averages[name], 2)
        if winner is None or gain > top_gain or (gain == top_gain and name < winner):
            winner = name
            top_gain = gain

    return (winner, top_gain)