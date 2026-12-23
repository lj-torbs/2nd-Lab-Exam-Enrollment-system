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


{"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]}

def _avg(student):
    scores = student["scores"]
    return sum(scores) / len(scores) if scores else 0

def rank_students(students):
    # sort by -average (descending), then name (ascending)
    ordered = sorted(students, key=lambda s: (-_avg(s), s["name"]))
    return [s["name"] for s in ordered]

def honor_roll(students, minimum=90):
    names = [s["name"] for s in students if _avg(s) >= minimum]
    return sorted(names)

def group_by_section(students):
    groups = {}
    for s in students:
        groups.setdefault(s["section"], []).append(s["name"])
    
    for section in groups:
        groups[section] = sorted(groups[section])
    return groups

def section_averages(students):
    totals = {}  # section -> [sum_of_avgs, count]
    for s in students:
        sec = s["section"]
        if sec not in totals:
            totals[sec] = [0, 0]
        totals[sec][0] += _avg(s)
        totals[sec][1] += 1
    
    return {sec: round(total / count, 2) 
            for sec, (total, count) in totals.items()}

def most_improved(before, after):
    before_avg = {s["name"]: _avg(s) for s in before}
    
    best_name = None
    best_gain = None
    
    # sort by name first so ties automatically keep the A-Z winner
    for s in sorted(after, key=lambda x: x["name"]):
        name = s["name"]
        gain = round(_avg(s) - before_avg[name], 2)
        if best_gain is None or gain > best_gain:
            best_name = name
            best_gain = gain
            
    return (best_name, best_gain)

if __name__ == "__main__":
    students = [
        {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]}, # 95
        {"name": "Ben Cruz", "section": "9B", "scores": [80, 80]},      # 80
        {"name": "Cara Diaz", "section": "9A", "scores": [95, 95]},     # 95
    ]
    print(rank_students(students))      # ['Ana Lim', 'Cara Diaz', 'Ben Cruz']
    print(honor_roll(students))         # ['Ana Lim', 'Cara Diaz']
    print(group_by_section(students))   # {'9A': ['Ana Lim', 'Cara Diaz'], '9B': ['Ben Cruz']}
    print(section_averages(students))   # {'9A': 95.0, '9B': 80.0}

    before = [{"name": "Ana Lim", "section": "9A", "scores": [80]}]
    after = [{"name": "Ana Lim", "section": "9A", "scores": [90, 95]}]
    print(most_improved(before, after)) # ('Ana Lim', 12.5)
