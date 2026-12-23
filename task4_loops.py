def main():
    sections = {}

    while True:
        try:
            line = input()
        except EOFError:
            break

        parts = line.strip().split()
        if not parts:
            continue

        cmd = parts[0].upper()

        if cmd == "QUIT":
            print("Goodbye")
            break
        elif cmd == "COUNT":
            total = sum(len(students) for students in sections.values())
            print(f"Total enrolled: {total}")
        elif cmd == "LIST":
            if len(parts) < 2:
                print("Missing details")
                continue
            section = parts[1].upper()
            students = sorted(sections.get(section, []))
            if not students:
                print(f"{section} (0/3): empty")
            else:
                print(f"{section} ({len(students)}/3): {', '.join(students)}")
        elif cmd == "ENROLL":
            if len(parts) < 3:
                print("Missing details")
                continue
            section = parts[1].upper()
            name = " ".join(parts[2:]).title()
            students = sections.setdefault(section, [])
            if name in students:
                print(f"Already enrolled: {name}")
            elif len(students) >= 3:
                print(f"Section {section} is full")
            else:
                students.append(name)
                print(f"Enrolled: {name} in {section}")
        elif cmd == "DROP":
            if len(parts) < 3:
                print("Missing details")
                continue
            section = parts[1].upper()
            name = " ".join(parts[2:]).title()
            students = sections.get(section, [])
            if name in students:
                students.remove(name)
                print(f"Dropped: {name} from {section}")
            else:
                print(f"Not found: {name} in {section}")
        else:
            print(f"Unknown command: {cmd}")


if __name__ == "__main__":
    main()
