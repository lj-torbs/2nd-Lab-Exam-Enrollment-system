MAX_SIZE = 3
sections = {}

while True:
    line = input()
    parts = line.split()
    if not parts:
        continue

    command = parts[0].upper()

    if command == "QUIT":
        print("Goodbye")
        break

    elif command == "ENROLL" or command == "DROP":
        if len(parts) < 3:
            print("Missing details")
            continue
        section = parts[1].upper()
        name = " ".join(word.capitalize() for word in parts[2:])
        members = sections.setdefault(section, [])

        if command == "ENROLL":
            if name in members:
                print("Already enrolled: " + name)
            elif len(members) >= MAX_SIZE:
                print("Section " + section + " is full")
            else:
                members.append(name)
                print("Enrolled: " + name + " in " + section)
        else:
            if name in members:
                members.remove(name)
                print("Dropped: " + name + " from " + section)
            else:
                print("Not found: " + name + " in " + section)

    elif command == "LIST":
        if len(parts) < 2:
            print("Missing details")
            continue
        section = parts[1].upper()
        members = sections.get(section, [])
        if members:
            names = ", ".join(sorted(members))
        else:
            names = "empty"
        print(section + " (" + str(len(members)) + "/" + str(MAX_SIZE) + "): " + names)

    elif command == "COUNT":
        total = 0
        for members in sections.values():
            total = total + len(members)
        print("Total enrolled: " + str(total))

    else:
        print("Unknown command: " + command)