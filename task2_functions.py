def letter_grade(avg):
    if avg >= 90:
        return "A"
    if avg >= 80:
        return "B"
    if avg >= 70:
        return "C"
    if avg >= 60:
        return "D"
    return "F"


def average(scores, drop_lowest=False):
    if not scores:
        return 0.0

    items = list(scores)
    if drop_lowest and len(items) > 1:
        lowest = min(items)
        items.remove(lowest)

    return round(sum(items) / len(items), 2)


def format_name(raw):
    parts = raw.split(",")
    last_clean = " ".join(parts[0].split()).title()
    if len(parts) < 2:
        return last_clean
    first_clean = " ".join(parts[1].split()).title()
    return f"{last_clean}, {first_clean}"


def student_id(last, first, year, number):
    yy = str(year)[-2:].zfill(2)
    last_init = last.strip()[0].upper()
    first_init = first.strip()[0].upper()
    num = f"{int(number):04d}"
    return f"{yy}-{last_init}{first_init}-{num}"
