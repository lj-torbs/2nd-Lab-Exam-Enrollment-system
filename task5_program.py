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


def format_name(raw):
    parts = raw.split(",")
    last_clean = " ".join(parts[0].split()).title()
    if len(parts) < 2:
        return last_clean
    first_clean = " ".join(parts[1].split()).title()
    return f"{last_clean}, {first_clean}"


def main():
    n_line = input().strip()
    if not n_line:
        return
    n = int(n_line)

    students = []
    for _ in range(n):
        line = input().strip()
        if not line:
            continue
        name_part, scores_part = line.split(";", 1)
        name = format_name(name_part)
        scores = [int(x.strip()) for x in scores_part.split(",") if x.strip()]
        avg = round(sum(scores) / len(scores), 2) if scores else 0.0
        grade = letter_grade(avg)
        students.append((name, avg, grade))

    if not students:
        return

    students.sort(key=lambda s: (-s[1], s[0]))

    ranked = []
    for idx, (name, avg, grade) in enumerate(students):
        if idx == 0:
            rank = 1
        elif avg == students[idx - 1][1]:
            rank = ranked[-1][0]
        else:
            rank = idx + 1
        ranked.append((rank, name, avg, grade))

    for rank, name, avg, grade in ranked:
        print(f"{rank}. {name} | {avg:.2f} | {grade}")

    print("---")

    class_avg = round(sum(s[1] for s in students) / len(students), 2)
    print(f"Class average: {class_avg:.2f}")

    top_name, top_avg = students[0][0], students[0][1]
    print(f"Highest: {top_name} ({top_avg:.2f})")

    passed = sum(1 for s in students if s[1] >= 60.0)
    failed = len(students) - passed
    print(f"Passed: {passed} Failed: {failed}")


if __name__ == "__main__":
    main()
