def _avg(scores):
    if not scores:
        return 0.0
    return sum(scores) / len(scores)


def rank_students(students):
    ordered = sorted(
        students,
        key=lambda s: (-_avg(s.get("scores", [])), s.get("name", "")),
    )
    return [s.get("name", "") for s in ordered]


def honor_roll(students, minimum=90):
    names = [
        s.get("name", "")
        for s in students
        if _avg(s.get("scores", [])) >= minimum
    ]
    return sorted(names)


def group_by_section(students):
    grouped = {}
    for s in students:
        sec = s.get("section", "")
        grouped.setdefault(sec, []).append(s.get("name", ""))
    for sec in grouped:
        grouped[sec].sort()
    return grouped


def section_averages(students):
    grouped = {}
    for s in students:
        sec = s.get("section", "")
        grouped.setdefault(sec, []).append(_avg(s.get("scores", [])))
    return {
        sec: round(sum(avgs) / len(avgs), 2)
        for sec, avgs in grouped.items()
        if avgs
    }


def most_improved(before, after):
    before_avg = {s.get("name", ""): _avg(s.get("scores", [])) for s in before}
    after_avg = {s.get("name", ""): _avg(s.get("scores", [])) for s in after}

    best_name = None
    best_gain = None
    for name, after_val in after_avg.items():
        if name not in before_avg:
            continue
        gain = after_val - before_avg[name]
        if (
            best_gain is None
            or gain > best_gain
            or (gain == best_gain and name < best_name)
        ):
            best_name = name
            best_gain = gain

    if best_name is None:
        return (None, 0.0)
    return (best_name, round(best_gain, 2))
