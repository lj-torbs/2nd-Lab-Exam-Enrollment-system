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
    pairs = []
    for i in range(len(students)):
        average = sum(students[i]["scores"]) / len(students[i]["scores"])
        pairs.append((-average, students[i]["name"]))
    pairs.sort()

    names = []
    for i in range(len(pairs)):
        names.append(pairs[i][1])
    return names


def honor_roll(students, minimum=90):
    names = []
    for i in range(len(students)):
        average = sum(students[i]["scores"]) / len(students[i]["scores"])
        if average >= minimum:
            names.append(students[i]["name"])
    names.sort()
    return names


def group_by_section(students):
    groups = {}
    for i in range(len(students)):
        section = students[i]["section"]
        if section not in groups:
            groups[section] = []
        groups[section].append(students[i]["name"])

    for section in groups:
        groups[section].sort()
    return groups
    


def section_averages(students):
    averages = {}
    for i in range(len(students)):
        section = students[i]["section"]
        average = sum(students[i]["scores"]) / len(students[i]["scores"])
        if section not in averages:
            averages[section] = []
        averages[section].append(average)

    for section in averages:
        averages[section] = round(sum(averages[section]) / len(averages[section]), 2)
    return averages
    


def most_improved(before, after):
    old_averages = {}
    for i in range(len(before)):
        average = sum(before[i]["scores"]) / len(before[i]["scores"])
        old_averages[before[i]["name"]] = average

    best_name = None
    best_gain = None
    for i in range(len(after)):
        name = after[i]["name"]
        average = sum(after[i]["scores"]) / len(after[i]["scores"])
        gain = round(average - old_averages[name], 2)
        if (best_gain is None or gain > best_gain
                or (gain == best_gain and name < best_name)):
            best_name = name
            best_gain = gain
    return best_name, best_gain
    
