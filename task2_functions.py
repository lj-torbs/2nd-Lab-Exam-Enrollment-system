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
    if len(scores) == 0:
        return 0.0

    values = list(scores)          
    if drop_lowest and len(values) > 1:
        values.remove(min(values))  

    return round(sum(values) / len(values), 2)


def format_name(raw):
    last, first = raw.split(",", 1)

    last_words = [word.capitalize() for word in last.split()]
    first_words = [word.capitalize() for word in first.split()]

    return " ".join(last_words) + ", " + " ".join(first_words)


def student_id(last, first, year, number):
    yy = str(year)[-2:]
    initials = last.strip()[0].upper() + first.strip()[0].upper()
    return f"{yy}-{initials}-{number:04d}"


if __name__ == "__main__":
    print(letter_grade(89.99))                    
    print(average([80, 90, 70]))                  
    print(average([80, 90, 70], drop_lowest=True))  
    print(average([50], drop_lowest=True))       
    print(average([]))                           
    print(format_name("  betco, algen "))  
    print(student_id("betco", "algen", 2026, 7))   
