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
class_sections = {}

while True:
    user_input = input()
    details = user_input.split()

    if not details:
        continue

    action = details[0].upper()

    if action == "QUIT":
        print("Goodbye")
        break

    elif action == "ENROLL":
        if len(details) < 3:
            print("Missing details")
            continue

        section_name = details[1].upper()
        student_name = " ".join(details[2:]).title()

        enrolled_students = class_sections.setdefault(section_name, [])

        if student_name in enrolled_students:
            print("Already enrolled: " + student_name)

        elif len(enrolled_students) == 3:
            print("Section " + section_name + " is full")

        else:
            enrolled_students.append(student_name)
            print("Enrolled: " + student_name + " in " + section_name)

    elif action == "DROP":
        if len(details) < 3:
            print("Missing details")
            continue

        section_name = details[1].upper()
        student_name = " ".join(details[2:]).title()

        enrolled_students = class_sections.get(section_name, [])

        if student_name in enrolled_students:
            enrolled_students.remove(student_name)
            print("Dropped: " + student_name + " from " + section_name)

        else:
            print("Not found: " + student_name + " in " + section_name)

    elif action == "LIST":
        if len(details) < 2:
            print("Missing details")
            continue

        section_name = details[1].upper()
        enrolled_students = sorted(class_sections.get(section_name, []))

        if not enrolled_students:
            print(section_name + " (0/3): empty")

        else:
            print(section_name + " (" + str(len(enrolled_students)) + "/3): " + ", ".join(enrolled_students))

    elif action == "COUNT":
        student_total = sum(len(group) for group in class_sections.values())
        print("Total enrolled: " + str(student_total))

    else:
        print("Unknown command: " + action)
