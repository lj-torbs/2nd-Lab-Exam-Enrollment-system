# Task 2: Functions (15 points)
#
# Write the four functions below. Keep the names and the parameters exactly as shown.
# Each function must RETURN its answer (do not print it). Do not call input() in this file.
# If you want to try your functions, put the test code under:   if __name__ == "__main__":
#
# 1. letter_grade(avg)
#      90 or more -> "A", 80 to 89.99 -> "B", 70 to 79.99 -> "C", 60 to 69.99 -> "D", below 60 -> "F"
#
# 2. average(scores, drop_lowest=False)
#      Average of a list of scores, rounded to 2 decimals. An empty list gives 0.0.
#      If drop_lowest is True, leave out ONE lowest score first (but never leave the list empty,
#      so a list with a single score keeps it). Do NOT change the list that was passed in.
#
# 3. format_name(raw)
#      raw looks like "  dela CRUZ,  juan  carlo " (last name, comma, first name).
#      Return "Dela Cruz, Juan Carlo": extra spaces removed, every word in Title Case.
#
# 4. student_id(last, first, year, number)
#      student_id("Cruz", "Juan", 2026, 7) returns "26-CJ-0007"
#      That is: last 2 digits of the year, a dash, the first letter of the last name and of the
#      first name in capitals, a dash, and the number padded with zeros to 4 digits.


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

    if drop_lowest:
        scores = sorted(scores)
        scores = scores[1:]

    return round(sum(scores) / len(scores), 2)
    pass


def format_name(raw):
    # Remove extra spaces and split by comma
    parts = raw.strip().split(',')
    last_name = parts[0].strip()
    first_name = parts[1].strip() if len(parts) > 1 else ""

    # Convert to title case
    last_name = last_name.title()
    first_name = first_name.title()

    # Return formatted name
    return f"{last_name}, {first_name}"


def student_id(last, first, year, number):
    # Get the last two digits of the year
    year_suffix = str(year)[-2:]

    # Get the first letters of the last and first names in capitals
    last_initial = last[0].upper()
    first_initial = first[0].upper()

    # Pad the number with zeros to 4 digits
    number_padded = f"{number:04d}"

    # Return the formatted student ID
    return f"{year_suffix}-{last_initial}{first_initial}-{number_padded}"
    pass
