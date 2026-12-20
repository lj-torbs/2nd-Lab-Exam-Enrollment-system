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
    # TODO
    ordered = sorted(
        students,
        key=lambda s: (-(sum(s["scores"]) / len(s["scores"])), s["name"]),
    )
    return [s["name"] for s in ordered]


def honor_roll(students, minimum=90):
    # TODO
    names = []
    for s in students:
        avg = sum(s["scores"]) / len(s["scores"])
        if avg >= minimum:
            names.append(s["name"])
    return sorted(names)         


def group_by_section(students):
    # TODO
    groups = {}
    for s in students:
       groups.setdefault(s["section"], []).append(s["name"])
    for section in groups:
        groups[section] = sorted(groups[section])
    return groups

    
def section_averages(students):
    # TODO
    avgs = {}
    for s in students:
        avg = sum(s["scores"]) / len(s["scores"])
        avgs.setdefault(s["section"], []).append(avg)
        result = {}
        for section in avgs:
            result[section] = round(sum(avgs[section]) / len(avgs[section]), 2)
    return result


def most_improved(before, after):
    # TODO
    before_avg = {}
    for s in before:
        before_avg[s["name"]] = sum(s["scores"]) / len(s["scores"])
    gains = []
    for s in after:
        after_avg =sum(s["scores"]) / len(s["scores"])
        gain = round(after_avg - before_avg[s["name"]], 2)
        gains.append((gain, s["name"]))
    best = sorted(gains, key=lambda g: (-g[0], g[1]))[0]
    return (best[1], best[0])

if __name__ == "__main__":
    demo = [
        {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
        {"name": "Cara Diaz", "section": "9A", "scores": [80, 85, 90]},
        {"name": "Ben Cruz", "section": "9B", "scores": [90, 95, 100]},
    ]
    print(rank_students(demo))
    print(honor_roll(demo))
    print(group_by_section(demo))
    print(section_averages(demo))
