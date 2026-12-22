def normalize_name(raw_name):
    return " ".join(raw_name.strip().split()).title()


def main():
    sections = {}

    while True:
        try:
            line = input()
        except EOFError:
            break

        stripped = line.strip()
        if not stripped:
            continue

        parts = stripped.split()
        cmd = parts[0].upper()

        if cmd == "QUIT":
            print("Goodbye")
            break

        if cmd == "COUNT":
            total = sum(len(students) for students in sections.values())
            print(f"Total enrolled: {total}")
            continue

        if cmd == "LIST":
            if len(parts) < 2:
                print("Missing details")
                continue
            section = parts[1].upper()
            students = sorted(sections.get(section, []))
            if not students:
                print(f"{section} (0/3): empty")
            else:
                print(f"{section} ({len(students)}/3): {', '.join(students)}")
            continue

        if cmd == "ENROLL":
            if len(parts) < 3:
                print("Missing details")
                continue
            section = parts[1].upper()
            student = normalize_name(" ".join(parts[2:]))
            enrolled = sections.setdefault(section, [])

            if student in enrolled:
                print(f"Already enrolled: {student}")
            elif len(enrolled) >= 3:
                print(f"Section {section} is full")
            else:
                enrolled.append(student)
                print(f"Enrolled: {student} in {section}")
            continue

        if cmd == "DROP":
            if len(parts) < 3:
                print("Missing details")
                continue
            section = parts[1].upper()
            student = normalize_name(" ".join(parts[2:]))
            enrolled = sections.get(section, [])

            if student in enrolled:
                enrolled.remove(student)
                print(f"Dropped: {student} from {section}")
            else:
                print(f"Not found: {student} in {section}")
            continue

        print(f"Unknown command: {cmd}")


if __name__ == "__main__":
    main()
