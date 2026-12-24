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
    ranked = []

    for s in students:
        avg = sum(s["scores"]) / len(s["scores"])
        ranked.append([s["name"], avg])

    for i in range(len(ranked)):
        for j in range(i + 1, len(ranked)):
            if ranked[j][1] > ranked[i][1] or (ranked[j][1] == ranked[i][1] and ranked[j][0] < ranked[i][0]):
                ranked[i], ranked[j] = ranked[j], ranked[i]

    names = []
    for s in ranked:
        names.append(s[0])

    return names


def honor_roll(students, minimum=90):
    honor = []

    for s in students:
        avg = sum(s["scores"]) / len(s["scores"])
        if avg >= minimum:
            honor.append(s["name"])

    return sorted(honor)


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
    sections = {}

    for s in students:
        section = s["section"]
        avg = sum(s["scores"]) / len(s["scores"])

        if section not in sections:
            sections[section] = []

        sections[section].append(avg)

    for section in sections:
        sections[section] = round(sum(sections[section]) / len(sections[section]), 2)

    return sections

def most_improved(before, after):
    best_name = ""
    best_gain = -999999

    for old in before:
        for new in after:
            if old["name"] == new["name"]:
                old_avg = sum(old["scores"]) / len(old["scores"])
                new_avg = sum(new["scores"]) / len(new["scores"])
                gain = round(new_avg - old_avg, 2)

                if gain > best_gain or (gain == best_gain and new["name"] < best_name):
                    best_name = new["name"]
                    best_gain = gain

    return best_name, best_gain


#TESTT

students = [
    {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
    {"name": "Ben Cruz", "section": "9B", "scores": [80, 85, 90]},
    {"name": "Cara Diaz", "section": "9A", "scores": [95, 95, 100]},
    {"name": "Dan Reyes", "section": "9B", "scores": [90, 90, 90]}
]

before = [
    {"name": "Ana Lim", "section": "9A", "scores": [70, 75, 80]},
    {"name": "Ben Cruz", "section": "9B", "scores": [80, 80, 80]},
    {"name": "Cara Diaz", "section": "9A", "scores": [85, 85, 85]}
]

after = [
    {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
    {"name": "Ben Cruz", "section": "9B", "scores": [85, 85, 85]},
    {"name": "Cara Diaz", "section": "9A", "scores": [95, 95, 100]}
]

print("1. Rank Students:", rank_students(students))
print("2. Honor Roll:", honor_roll(students))
print("3. Group by Section:", group_by_section(students))
print("4. Section Averages:", section_averages(students))
print("5. Most Improved:", most_improved(before, after))
