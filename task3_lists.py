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
    scores = student["scores"]
    if len(scores) == 0:
        return 0.0
    return sum(scores) / len(scores)


def rank_students(students):
    ordered = sorted(students, key=lambda s: (-_avg(s), s["name"]))
    return [s["name"] for s in ordered]


def honor_roll(students, minimum=90):
    names = [s["name"] for s in students if _avg(s) >= minimum]
    return sorted(names)


def group_by_section(students):
    groups = {}
    for s in students:
        section = s["section"]
        if section not in groups:
            groups[section] = []
        groups[section].append(s["name"])

    for section in groups:
        groups[section].sort()   
    return groups


def section_averages(students):
    totals = {}
    for s in students:
        section = s["section"]
        if section not in totals:
            totals[section] = []
        totals[section].append(_avg(s))

    result = {}
    for section, avgs in totals.items():
        result[section] = round(sum(avgs) / len(avgs), 2)
    return result


def most_improved(before, after):
    before_avgs = {s["name"]: _avg(s) for s in before}

    best_name = None
    best_gain = None
    for s in after:
        name = s["name"]
        gain = round(_avg(s) - before_avgs[name], 2)
        if (best_gain is None
                or gain > best_gain
                or (gain == best_gain and name < best_name)):
            best_name = name
            best_gain = gain

    return (best_name, best_gain)


if __name__ == "__main__":
    students = [
        {"name": "Algen Betco", "section": "9A", "scores": [90, 95, 100]},
        {"name": "Sigmon Cruz", "section": "9B", "scores": [80, 85, 90]},
        {"name": "Toby Mal", "section": "9A", "scores": [95, 95, 95]},
    ]
    print(rank_students(students))     
    print(honor_roll(students))       
    print(group_by_section(students)) 
    print(section_averages(students))  

    later = [
        {"name": "Algen Betco", "section": "9A", "scores": [95, 95, 100]},
        {"name": "Sigmon Cruz", "section": "9B", "scores": [90, 90, 95]},
        {"name": "Toby Mal", "section": "9A", "scores": [95, 95, 95]},
    ]
    print(most_improved(students, later))  