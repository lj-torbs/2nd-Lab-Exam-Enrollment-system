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
    last_part, first_part = raw.split(",", 1)
    last_clean = " ".join(last_part.strip().split()).title()
    first_clean = " ".join(first_part.strip().split()).title()
    return f"{last_clean}, {first_clean}"

def main():
    n = int(input().strip())
    students = []

    for _ in range(n):
        line = input().strip()
        raw_name, raw_scores = line.split(";", 1)
        name = format_name(raw_name)
        scores = [int(x.strip()) for x in raw_scores.split(",") if x.strip()]
        avg = round(sum(scores) / len(scores), 2) if scores else 0.0
        students.append((name, avg))

    students.sort(key=lambda item: (-item[1], item[0]))

    prev_avg = None
    rank = 0
    for idx, (name, avg) in enumerate(students, start=1):
        if avg != prev_avg:
            rank = idx
            prev_avg = avg
        print(f"{rank}. {name} | {avg:.2f} | {letter_grade(avg)}")

    print("---")
    class_avg = round(sum(s[1] for s in students) / len(students), 2) if students else 0.0
    print(f"Class average: {class_avg:.2f}")
    if students:
        print(f"Highest: {students[0][0]} ({students[0][1]:.2f})")
    passed = sum(1 for _, avg in students if avg >= 60.00)
    failed = len(students) - passed
    print(f"Passed: {passed} Failed: {failed}")

if __name__ == "__main__":
    main()
