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
    ranked = sorted(
        students, 
        key=lambda s: (-(sum(s["scores"])/len(s["scores"])),s["name"]),
    )
    return[s["name"]for s in ranked] 
    pass


def honor_roll(students, minimum=90):
    # TODO
    qualified = [
        s["name"]
        for s in students
        if(sum(s["scores"])/ len(s["scores"])) >= minimum
    ]
    return sorted(qualified)
    pass


def group_by_section(students):
    # TODO
    sections = {}
    for s in students:
        sec = s["section"]
        if sec not in sections:
            sections[sec] = []
        sections[sec].append(s["name"])
    for sec in sections:
        sections[sec].sort()
    return sections        
    pass


def section_averages(students):
    # TODO
    section_scores = {}
    for s in students:
        sec = s["section"]
        if sec not in section_scores:
            section_scores[sec] = []
        section_scores[sec].append(sum(s["scores"])/ len(s["scores"]))   
    return {
        sec: round(sum(avgs)/ len(avgs),2)
        for sec, avgs in section_scores.items()
    }    
    pass


def most_improved(before, after):
    # TODO
    before_avg = {
        s["name"]: sum(s["scores"])/ len(s["scores"]) for s in before
    }
    gains = []
    for s in after:
        name = s["name"]
        after_avg = sum(s["scores"])/ len(s["scores"])
        gain =round(after_avg - before_avg[name],2)
        gains.append((name,gain))
    return min(gains, key=lambda item: (-item[1],item[0]))    
    pass
