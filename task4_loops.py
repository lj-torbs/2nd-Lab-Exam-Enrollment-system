# Task 4: The enrollment desk (25 points)
#
# Write a program that keeps asking for commands (one per line, using input()) until the command is QUIT.
# It tracks which students are enrolled in each section. A section holds at most 3 students.
#
# Commands (the command word and section can be typed in any capitalisation, with extra spaces):
#
#   ENROLL <section> <student name>
#       Names can have several words. Store and print them in Title Case with single spaces.
#       Already in that section -> print   Already enrolled: Ana Lim
#       Section already has 3   -> print   Section 9A is full
#       Otherwise add them      -> print   Enrolled: Ana Lim in 9A
#       (Check "already enrolled" before "full". The same name may be in two different sections.)
#
#   DROP <section> <student name>
#       Found     -> print   Dropped: Ana Lim from 9A
#       Not found -> print   Not found: Ana Lim in 9A
#
#   LIST <section>
#       Print the section in capitals, how many are in it out of 3, and the names A to Z:
#           9A (2/3): Ana Lim, Cara Diaz
#       An empty section prints:   10B (0/3): empty
#
#   COUNT
#       Print   Total enrolled: 5     (all sections together)
#
#   QUIT
#       Print   Goodbye   and stop. Nothing after QUIT is read.
#
# Other rules:
#   - A blank line is ignored (print nothing).
#   - ENROLL or DROP with a missing section or name, or LIST without a section: print   Missing details
#   - Any other command word: print   Unknown command: HELLO     (the word in capitals)
#   - Section names are always shown in capitals: "9b" becomes "9B".
#
# Example session (what you type, then what the program prints):
#     enroll 9a ana lim       ->  Enrolled: Ana Lim in 9A
#     LIST 9A                 ->  9A (1/3): Ana Lim
#     quit                    ->  Goodbye
#
# RULE: never put text inside input(). The tests type the commands for you and compare your printed lines.

# TODO: write your program below
MAX_CAPACITY = 3


def normalize_name(raw_name: str) -> str:
    return " ".join(raw_name.split()).title()


def main() -> None:
    sections: dict[str, list[str]] = {}

    while True:
        line = input()
        if not line.strip():
            continue

        parts = line.strip().split()
        command = parts[0].upper()

        if command == "QUIT":
            print("Goodbye")
            break

        elif command == "COUNT":
            total = sum(len(students) for students in sections.values())
            print(f"Total enrolled: {total}")

        elif command == "LIST":
            if len(parts) < 2:
                print("Missing details")
                continue

            section = parts[1].upper()
            students = sorted(sections.get(section, []))
            if not students:
                print(f"{section} (0/{MAX_CAPACITY}): empty")
            else:
                names_str = ", ".join(students)
                print(f"{section} ({len(students)}/{MAX_CAPACITY}): {names_str}")

        elif command == "ENROLL":
            if len(parts) < 3:
                print("Missing details")
                continue

            section = parts[1].upper()
            student = normalize_name(" ".join(parts[2:]))
            students = sections.setdefault(section, [])

            if student in students:
                print(f"Already enrolled: {student}")
            elif len(students) >= MAX_CAPACITY:
                print(f"Section {section} is full")
            else:
                students.append(student)
                print(f"Enrolled: {student} in {section}")

        elif command == "DROP":
            if len(parts) < 3:
                print("Missing details")
                continue

            section = parts[1].upper()
            student = normalize_name(" ".join(parts[2:]))
            students = sections.get(section, [])

            if student in students:
                students.remove(student)
                print(f"Dropped: {student} from {section}")
            else:
                print(f"Not found: {student} in {section}")

        else:
            print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()