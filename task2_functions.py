def letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def average(scores, drop_lowest=False):
    if not scores:
        return 0.0
    working = list(scores)
    if drop_lowest and len(working) > 1:
        working.remove(min(working))
    return round(sum(working) / len(working), 2)


def format_name(raw):
    last_part, first_part = raw.split(",", 1)
    last_clean = " ".join(last_part.strip().split()).title()
    first_clean = " ".join(first_part.strip().split()).title()
    return f"{last_clean}, {first_clean}"


def student_id(last, first, year, number):
    yr = str(year)[-2:].zfill(2)
    initials = f"{last.strip()[0].upper()}{first.strip()[0].upper()}"
    num = f"{number:04d}"
    return f"{yr}-{initials}-{num}"
