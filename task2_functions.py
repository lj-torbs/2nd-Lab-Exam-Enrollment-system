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
        items.remove(min(items))
    return round(sum(items) / len(items), 2)

def format_name(raw):
    parts = raw.split(",", 1)
    formatted_parts = [" ".join(part.split()).title() for part in parts]
    return ", ".join(formatted_parts)


def student_id(last, first, year, number):
    last_clean = last.strip()
    first_clean = first.strip()
    last_initial = last_clean[0].upper() if last_clean else ""
    first_initial = first_clean[0].upper() if first_clean else ""
    year_part = f"{abs(int(year)) % 100:02d}"
    initials = f"{last_initial}{first_initial}"
    number_part = f"{int(number):04d}"
    return f"{year_part}-{initials}-{number_part}"


if __name__ == "__main__":
    assert letter_grade(95) == "A"
    assert letter_grade(89.99) == "B"
    assert letter_grade(70) == "C"
    assert letter_grade(65) == "D"
    assert letter_grade(59.9) == "F"

    scores = [70, 80, 90, 70]
    assert average(scores) == 77.5
    assert average(scores, drop_lowest=True) == 80.0
    assert scores == [70, 80, 90, 70]
    assert average([85], drop_lowest=True) == 85.0
    assert average([]) == 0.0

    assert format_name("  dela CRUZ,  juan  carlo ") == "Dela Cruz, Juan Carlo"

    assert student_id("Cruz", "Juan", 2026, 7) == "26-CJ-0007"
    print("All tests passed!")