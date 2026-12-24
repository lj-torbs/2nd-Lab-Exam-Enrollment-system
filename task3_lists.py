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

def get_avg(scores):
    return sum(scores) / len(scores)


def rank_students(students):
    pairs = []
    for student in students:
        avg = get_avg(student["scores"])
        pairs.append((-avg, student["name"]))

    pairs.sort()

    result = []
    for item in pairs:
        result.append(item[1])
    return result


def honor_roll(students, minimum=90):
    names = []
    for student in students:
        avg = get_avg(student["scores"])
        if avg >= minimum:
            names.append(student["name"])

    names.sort()
    return names


def group_by_section(students):
    groups = {}
    for student in students:
        section = student["section"]
        if section not in groups:
            groups[section] = []
        groups[section].append(student["name"])

    for section in groups:
        groups[section].sort()

    return groups


def section_averages(students):
    totals = {}
    counts = {}
    for student in students:
        section = student["section"]
        avg = get_avg(student["scores"])
        if section not in totals:
            totals[section] = 0
            counts[section] = 0
        totals[section] = totals[section] + avg
        counts[section] = counts[section] + 1

    result = {}
    for section in totals:
        result[section] = round(totals[section] / counts[section], 2)
    return result


def most_improved(before, after):
    before_avgs = {}
    for student in before:
        before_avgs[student["name"]] = get_avg(student["scores"])

    best_name = ""
    best_gain = None

    for student in after:
        name = student["name"]
        after_avg = get_avg(student["scores"])
        gain = round(after_avg - before_avgs[name], 2)

        if best_gain is None or gain > best_gain:
            best_gain = gain
            best_name = name
        elif gain == best_gain and name < best_name:
            best_name = name

    return (best_name, best_gain)
