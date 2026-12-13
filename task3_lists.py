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


def average(student):
    scores = student["scores"]
    if len(scores) == 0:
        return 0.0
    return sum(scores) / len(scores)

def rank_students(students):
    ranked = sorted(
        students,
        key = lambda student: (
            -average(student),
            student["name"].casefold()
        )
    )
    return [student["name"] for student in ranked]


def honor_roll(students, minimum=90):
    names = []
    for student in students:
        if average(student) >= minimum:
            names.append(student["name"])
    return sorted(names, key = str.casefold)


def group_by_section(students):
    groups = {}
    for student in students:
        section = student["section"]
        name = student["name"]
        if section not in groups:
            groups[section] = []
        groups[section].append(name)
        
    for section in groups:
        groups[section].sort(key=str.casefold)
            
    return groups


def section_averages(students):
    totals = {}
    counts = {}
    
    for student in students:
        section = student["section"]
        avg = average(student)
        if section not in totals:
            totals[section] = 0
            counts[section] = 0
        totals[section] += avg
        counts[section] += 1
    result = {}
    for section in totals:
        result[section] = round(
            totals[section] / counts[section], 2
        )
    return result


def most_improved(before, after):
    before_averages = {}
    for student in before:
        before_averages[student["name"]] = average(student)
    improvements = []
    for student in after:
        name = student["name"]
        old_average = before_averages[name]
        new_average = average(student)
        gain = round(new_average - old_average, 2)
        
        improvements.append((name, gain))
    improvements.sort(key = lambda item: (
        -item[1],
        item[0].casefold()
    ))
    return improvements[0]

if __name__ == "__main__":
    students = [
        {"name": "Ana lim", "section": "9A", "scores": [90, 95, 100]},
        {"name": "Ben Cruz", "section": "9B", "scores": [80, 85, 90]},
        {"name": "cara Diaz", "section": "9A", "scores": [95, 95, 100]}
    ]
    print(rank_students(students))
    print(honor_roll(students))
    print(group_by_section(students))
    print(section_averages(students))