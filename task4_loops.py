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

CAPACITY = 3


def main():
    sections = {}
    while True:
        try:
            parts = input().split()
        except EOFError:
            break
        if not parts:
            continue

        command = parts[0].upper()
        if command == "QUIT":
            print("Goodbye")
            break
        if command == "COUNT":
            total = sum(len(names) for names in sections.values())
            print(f"Total enrolled: {total}")
            continue
        if command not in ("ENROLL", "DROP", "LIST"):
            print(f"Unknown command: {command}")
            continue
        if len(parts) < 2 or (command != "LIST" and len(parts) < 3):
            print("Missing details")
            continue

        section = parts[1].upper()
        names = sections.setdefault(section, [])
        if command == "LIST":
            roster = ", ".join(sorted(names)) if names else "empty"
            print(f"{section} ({len(names)}/{CAPACITY}): {roster}")
            continue

        name = " ".join(parts[2:]).title()
        if command == "ENROLL":
            if name in names:
                print(f"Already enrolled: {name}")
            elif len(names) >= CAPACITY:
                print(f"Section {section} is full")
            else:
                names.append(name)
                print(f"Enrolled: {name} in {section}")
        elif command == "DROP":
            if name in names:
                names.remove(name)
                print(f"Dropped: {name} from {section}")
            else:
                print(f"Not found: {name} in {section}")


if __name__ == "__main__":
    main()
