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


def _student_avg(student):
    scores = student["scores"]
    return sum(scores) / len(scores) if scores else 0.0


def rank_students(students):
    # Sort by descending average (-avg), then ascending name (A to Z)
    ranked = sorted(students, key=lambda s: (-_student_avg(s), s["name"]))
    return [s["name"] for s in ranked]


def honor_roll(students, minimum=90):
    qualified = [s["name"] for s in students if _student_avg(s) >= minimum]
    return sorted(qualified)


def group_by_section(students):
    grouped = {}
    for s in students:
        sec = s["section"]
        if sec not in grouped:
            grouped[sec] = []
        grouped[sec].append(s["name"])

    for sec in grouped:
        grouped[sec].sort()

    return grouped


def section_averages(students):
    section_totals = {}
    for s in students:
        sec = s["section"]
        if sec not in section_totals:
            section_totals[sec] = []
        section_totals[sec].append(_student_avg(s))

    return {
        sec: round(sum(avgs) / len(avgs), 2)
        for sec, avgs in section_totals.items()
    }


def most_improved(before, after):
    before_avgs = {s["name"]: _student_avg(s) for s in before}
    best_name = None
    best_gain = None

    for s in after:
        name = s["name"]
        gain = round(_student_avg(s) - before_avgs[name], 2)

        if (
            best_gain is None
            or gain > best_gain
            or (gain == best_gain and name < best_name)
        ):
            best_gain = gain
            best_name = name

    return (best_name, best_gain)


if __name__ == "__main__":
    sample = [
        {"name": "Quinones Ewen", "section": "CODE1974", "scores": [80, 88, 90]},
        {"name": "Bermudez windell", "section": "CODE1974", "scores": [90, 95, 100]},
        {"name": "Carreon Danika", "section": "CODE1974", "scores": [80, 85, 90]},
    ]
    print(rank_students(sample))      
    print(honor_roll(sample))         
    print(group_by_section(sample))  
    print(section_averages(sample))   
