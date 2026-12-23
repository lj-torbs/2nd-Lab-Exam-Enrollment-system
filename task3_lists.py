def _avg(student):
    scores = student.get("scores", [])
    return round(sum(scores) / len(scores), 2) if scores else 0.0

def rank_students(students):
    ordered = sorted(students, key=lambda s: (-_avg(s), s["name"]))
    return [s["name"] for s in ordered]

def honor_roll(students, minimum=90):
    qualified = [s["name"] for s in students if _avg(s) >= minimum]
    return sorted(qualified)

def group_by_section(students):
    groups = {}
    for s in students:
        sec = s["section"]
        groups.setdefault(sec, []).append(s["name"])
    return {sec: sorted(names) for sec, names in groups.items()}

def section_averages(students):
    groups = {}
    for s in students:
        sec = s["section"]
        groups.setdefault(sec, []).append(_avg(s))
    return {sec: round(sum(avgs) / len(avgs), 2) for sec, avgs in groups.items()}

def most_improved(before, after):
    before_map = {s["name"]: _avg(s) for s in before}
    best_name = None
    best_gain = None
    for s in after:
        name = s["name"]
        gain = round(_avg(s) - before_map[name], 2)
        if best_gain is None or gain > best_gain or (gain == best_gain and name < best_name):
            best_gain = gain
            best_name = name
    return (best_name, best_gain)
