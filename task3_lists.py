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
    return sum(scores) / len(scores) if scores else 0.0


def rank_students(students):
    # Sort by descending average (-_avg), then ascending name (A to Z)
    ordered = sorted(students, key=lambda s: (-_avg(s["scores"]), s["name"]))
    return [s["name"] for s in ordered]


def honor_roll(students, minimum=90):
    qualifying = [s["name"] for s in students if _avg(s["scores"]) >= minimum]
    return sorted(qualifying)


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
    section_avgs = {}
    for s in students:
        sec = s["section"]
        if sec not in section_avgs:
            section_avgs[sec] = []
        section_avgs[sec].append(_avg(s["scores"]))

    return {
        sec: round(sum(avgs) / len(avgs), 2)
        for sec, avgs in section_avgs.items()
    }


def most_improved(before, after):
    if not before or not after:
        return None

    before_map = {s["name"]: _avg(s["scores"]) for s in before}
    best_name = None
    best_gain = None

    for s in after:
        name = s["name"]
        gain = round(_avg(s["scores"]) - before_map[name], 2)
        if (
            best_gain is None
            or gain > best_gain
            or (gain == best_gain and name < best_name)
        ):
            best_gain = gain
            best_name = name

    return (best_name, best_gain)


if __name__ == "__main__":
    sample_before = [
        {"name": "Ana Lim", "section": "9A", "scores": [80, 85, 80]},
        {"name": "Ben Cruz", "section": "9B", "scores": [70, 75, 80]},
        {"name": "Cara Diaz", "section": "9A", "scores": [90, 95, 100]},
    ]
    sample_after = [
        {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]},
        {"name": "Ben Cruz", "section": "9B", "scores": [80, 85, 90]},
        {"name": "Cara Diaz", "section": "9A", "scores": [90, 95, 100]},
    ]

    print(rank_students(sample_after))       
    print(honor_roll(sample_after))          
    print(group_by_section(sample_after))   
    print(section_averages(sample_after))    
    print(most_improved(sample_before, sample_after))  