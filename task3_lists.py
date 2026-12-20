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
    ranked = sorted(
        students,
        key=lambda s: (
            -(sum(s["scores"]) / len(s["scores"])) if s["scores"] else 0.0,
            s["name"],
        ),
    )
    return [s["name"] for s in ranked]

def honor_roll(students, minimum=90):
    return sorted(
        s["name"]
        for s in students
        if (sum(s["scores"]) / len(s["scores"]) if s["scores"] else 0.0) >= minimum
    )


def group_by_section(students):
    groups = {}
    for s in students:
        groups.setdefault(s["section"], []).append(s["name"])
    return {section: sorted(names) for section, names in groups.items()}

def section_averages(students):
    section_avgs = {}
    for s in students:
        avg = sum(s["scores"]) / len(s["scores"]) if s["scores"] else 0.0
        section_avgs.setdefault(s["section"], []).append(avg)
    return {
        section: round(sum(avgs) / len(avgs), 2)
        for section, avgs in section_avgs.items()
    }


def most_improved(before, after):
    before_avgs = {
        s["name"]: (sum(s["scores"]) / len(s["scores"]) if s["scores"] else 0.0)
        for s in before
    }
    gains = [
        (
            s["name"],
            round(
                (sum(s["scores"]) / len(s["scores"]) if s["scores"] else 0.0)
                - before_avgs[s["name"]],
                2,
            ),
        )
        for s in after
    ]
    return min(gains, key=lambda item: (-item[1], item[0]))

if __name__ == "__main__":
    students = [
        {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
        {"name": "Ben Cruz", "section": "9B", "scores": [80, 85, 90]},
        {"name": "Cara Diaz", "section": "9A", "scores": [95, 95, 95]},
    ]

    for name in rank_students(students):
        print("rank:", name)

    for name in honor_roll(students):
        print("honor:", name)

    for section, names in group_by_section(students).items():
        print("group:", section, names)

    for section, avg in section_averages(students).items():
        print("section_avg:", section, avg)

    before = [
        {"name": "Ana Lim", "section": "9A", "scores": [80, 80]},
        {"name": "Ben Cruz", "section": "9B", "scores": [70, 70]},
    ]
    after = [
        {"name": "Ana Lim", "section": "9A", "scores": [90, 90]},
        {"name": "Ben Cruz", "section": "9B", "scores": [80, 80]},
    ]
    for label, value in [("most_improved", most_improved(before, after))]:
        print(label, value)