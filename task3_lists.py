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
        key=lambda s: (-sum(s["scores"]) / len(s["scores"]), s["name"])
    )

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
        section = student["section"]

        if section not in groups:
            groups[section] = []

        groups[section].append(student["name"])

    for section in groups:
        groups[section].sort()

    return groups


def section_averages(students):
    groups = {}

    for student in students:
        section = student["section"]
        avg = sum(student["score"]) / len(student["scores"])

        if section not in groups:
            groups[section] = []

        groups[section].append(avg)

    result = {}

    for section in groups:
        result[section]= round(
            sum(groups[section]) / len(groups[section]), 2
        )

    return result
    

def most_improved(before, after):
    gains = []

    for old_student in before:
        name = old_student["name"]

        for new_student in after:
            if new_student["name"] == name:
                old_avg = sum(old_student["scores"]) / len(old_student["scores"])
                new_avg = sum(new_student["scores"]) / len(new_student["scores"])

                gain = round(new_avg - old_avg, 2) 
                gains.append((name, gain))
                break
    gains.sort(key=lambda item: (-item[1], item[0]))
    
    return gains[0]