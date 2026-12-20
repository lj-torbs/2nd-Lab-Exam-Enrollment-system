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


def _avg(scores):
    return sum(scores) / len(scores)


def rank_students(students):
    sorted_students = sorted(
        students,
        key=lambda s: (-_avg(s["scores"]), s["name"])
    )
    return [s["name"] for s in sorted_students]


def honor_roll(students, minimum=90):
    qualified = [s["name"] for s in students if _avg(s["scores"]) >= minimum]
    return sorted(qualified)


def group_by_section(students):
    groups = {}
    for s in students:
        sec = s["section"]
        groups.setdefault(sec, []).append(s["name"])
    return {sec: sorted(names) for sec, names in groups.items()}


def section_averages(students):
    groups = {}
    for s in students:
        sec = s["section"]
        groups.setdefault(sec, []).append(_avg(s["scores"]))
    return {sec: round(sum(avgs) / len(avgs), 2) for sec, avgs in groups.items()}


def most_improved(before, after):
    before_avgs = {s["name"]: _avg(s["scores"]) for s in before}
    gains = []
    for s in after:
        name = s["name"]
        if name in before_avgs:
            gain = round(_avg(s["scores"]) - before_avgs[name], 2)
            gains.append((name, gain))
    gains.sort(key=lambda item: (-item[1], item[0]))
    return gains[0]


if __name__ == "__main__":
    sample_students = [
        {"name": "Marco Reyes", "section": "10A", "scores": [88, 92, 90]},
        {"name": "Sofia Mendoza", "section": "10B", "scores": [95, 96, 94]},
        {"name": "Liam Tan", "section": "10A", "scores": [78, 82, 80]},
        {"name": "Chloe Bautista", "section": "10B", "scores": [90, 91, 89]},
    ]
    sample_after = [
        {"name": "Marco Reyes", "section": "10A", "scores": [91, 93, 92]},
        {"name": "Sofia Mendoza", "section": "10B", "scores": [96, 97, 95]},
        {"name": "Liam Tan", "section": "10A", "scores": [86, 89, 88]},
        {"name": "Chloe Bautista", "section": "10B", "scores": [92, 93, 91]},
    ]

    print("Ranked:", rank_students(sample_students))
    print("Honor Roll:", honor_roll(sample_students))
    print("By Section:", group_by_section(sample_students))
    print("Section Averages:", section_averages(sample_students))
    print("Most Improved:", most_improved(sample_students, sample_after))
