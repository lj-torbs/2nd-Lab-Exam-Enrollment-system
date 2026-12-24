# Task 5: Class report (15 points)
#
# Combine your work from Tasks 2 and 3 into one program. Copy and paste the functions you need
# from your own earlier files (letter_grade and format_name are a good start).
#
# Input (use input()):
#     line 1:      the number of students, N
#     next N lines: a student in this shape:   last, first;score1,score2,score3
#                   (the name can have messy spaces and capitals, the scores are whole numbers,
#                   and a student can have any number of scores)
#
# Example input:
#     3
#     lim, ana;90,95,100
#     cruz, ben;80,85,90
#       dela CRUZ,  juan  carlo ;70,75,80
#
# Output, in this order:
#   1. One line per student, best average first (equal averages: names A to Z):
#          <rank>. <Last, First> | <average with 2 decimals> | <letter grade>
#      The average is rounded to 2 decimals BEFORE ranking and grading.
#      Equal averages share the same rank, and the next rank skips ahead: 1, 1, 3.
#      Names are cleaned with format_name from Task 2. Letter grades work as in Task 2.
#   2. A line with exactly three dashes:   ---
#   3. Class average (the average of the students' averages, rounded to 2 decimals):
#          Class average: 82.50
#   4. The top student (the first line of the table):
#          Highest: Lim, Ana (95.00)
#   5. A student passes with an average of 60.00 or more:
#          Passed: 3 Failed: 1
#
# RULE: never put text inside input(). The tests type the answers for you and compare your printed lines.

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


def format_name(raw):
    if "," not in raw:
        return " ".join(raw.split()).title()

    last_part, first_part = raw.split(",", 1)
    last_clean = " ".join(last_part.split()).title()
    first_clean = " ".join(first_part.split()).title()
    return f"{last_clean}, {first_clean}"


def main():
    first_line = input().strip()
    if not first_line:
        return

    n = int(first_line)
    records = []

    for _ in range(n):
        line = input().strip()
        if not line:
            continue

        raw_name, raw_scores = line.split(";", 1)
        name = format_name(raw_name)
        scores = [int(x.strip()) for x in raw_scores.split(",") if x.strip()]

        avg = round(sum(scores) / len(scores), 2) if scores else 0.0
        grade = letter_grade(avg)

        records.append({
            "name": name,
            "avg": avg,
            "grade": grade,
        })

    if not records:
        return

    # Highest average first; tie-breaker: name A to Z
    records.sort(key=lambda r: (-r["avg"], r["name"]))

    # Competition ranking: 1, 1, 3
    ranked = []
    for idx, rec in enumerate(records):
        if idx == 0:
            rank = 1
        elif rec["avg"] == records[idx - 1]["avg"]:
            rank = ranked[idx - 1][0]
        else:
            rank = idx + 1
        ranked.append((rank, rec))

    for rank, rec in ranked:
        print(f"{rank}. {rec['name']} | {rec['avg']:.2f} | {rec['grade']}")

    print("---")

    class_avg = round(sum(r["avg"] for r in records) / len(records), 2)
    top = records[0]
    passed = sum(1 for r in records if r["avg"] >= 60.0)
    failed = len(records) - passed

    print(f"Class average: {class_avg:.2f}")
    print(f"Highest: {top['name']} ({top['avg']:.2f})")
    print(f"Passed: {passed} Failed: {failed}")


if __name__ == "__main__":
    main()
