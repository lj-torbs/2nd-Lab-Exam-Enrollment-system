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
    ranking = []
    for student in students:
        scores = student["scores"]
        total = 0

        for score in scores:
            total = total + score
        average = total / len(scores)
        ranking.append((student["name"], average))
        ranking.sort()
        ranking.sort(key=lambda x: x[1], reverse=True)
        names = []

        for item in ranking:
            names.append(item[0])

            return names


def honor_roll(students, minimum=90):
    # TODO
    names = []

    for student in students:
        scores = student["scores"]
        total = 0

        for score in scores:
            total = total + score
        average = total / len(scores)

        if average >= minimum:
            names.append(student["name"])

            names.sort()
            return names


def group_by_section(students):
    # TODO
    def group_by_section(students):
        sections = {}
        for student in students:
            section = student["section"]
            name = student["name"]

            if section not in sections:
                sections[section] = []
            sections[section].append(name)

            for section in sections:
                sections[section].sort()
                return sections 


def section_averages(students):
    # TODO
    sections = {}
    counts = {}

    for student in students:
        section = student["section"]
        scores = student["scores"]
        total = 0

        for score in scores:
            total = total + score

        average = total / len(scores)
        if section not in sections:
            sections[section] = 0
            counts[section] = 0

            sections[section] = sections[section] + average
            counts[section] = counts[section] + 1

            for section in sections:
                sections[section] = round(sections[section] / counts[section], 2)
                return sections


def most_improved(before, after):
    # TODO
    best_name = ""
    best_gain = None    

    for old_student in before:
        name = old_student["name"]

        old_total = 0
        for score in old_student["scores"]:
            old_total = old_total + score

            old_average = old_total / len(old_student["scores"])
            for new_student in after:
                if new_student["name"] == name:
                    new_total = 0
                    for score in new_student["scores"]:
                        new_total = new_total + score

                        new_average = new_total / len(new_student["scores"])
                        gain = round(new_average - old_average, 2)

                        if best_gain is None or gain > best_gain or (gain == best_gain and name < best_name):
                            best_gain = gain
                            best_name = name
                            return (best_name, best_gain)
