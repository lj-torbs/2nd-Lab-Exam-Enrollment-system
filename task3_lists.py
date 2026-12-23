# Task 3: Lists and dictionaries (15 points)
#
# A student is a dictionary like this:
#     {"name": "Ana Lim", "section": "9A", "scores": [90, 95, 100]}
# A student's average is the sum of their scores divided by how many scores they have
# (do not round it until the function says so).
#
# Write the five functions below. Keep the names and parameters. RETURN the answer, do not print.
# Do NOT change the lists or dictionaries that are passed in (copy first if you need to sort).
# Do not call input() in this file.
#
# 1. rank_students(students)
#      List of names, best average first. If two averages are equal, sort those names A to Z.
#
# 2. honor_roll(students, minimum=90)
#      List of names (A to Z) of students whose average is at least `minimum`.
#
# 3. group_by_section(students)
#      Dictionary: section -> list of names in that section (A to Z).
#      Example: {"9A": ["Ana Lim", "Cara Diaz"], "9B": ["Ben Cruz"]}
#
# 4. section_averages(students)
#      Dictionary: section -> the average of that section's students' averages, rounded to 2 decimals.
#
# 5. most_improved(before, after)
#      `before` and `after` are two lists with the same students (same names, different scores).
#      Find who gained the most: gain = after average - before average, rounded to 2 decimals.
#      Return a tuple (name, gain). If two students have the same gain, return the name that comes first A to Z.


def rank_students(students):
    
    student_averages = [(student["name"], sum(student["scores"]) / len(student["scores"])) for student in students]
    
    
    student_averages.sort(key=lambda x: (-x[1], x[0]))
    
    
    return [name for name, avg in student_averages]


def honor_roll(students, minimum=90):
    
    student_averages = [(student["name"], sum(student["scores"]) / len(student["scores"])) for student in students]
    
   
    honor_students = [name for name, avg in student_averages if avg >= minimum]
    
   
    honor_students.sort()
    
    return honor_students


def group_by_section(students):
    
    section_dict = {}
    
    
    for student in students:
        section = student["section"]
        name = student["name"]
        
        if section not in section_dict:
            section_dict[section] = []
        section_dict[section].append(name)
    
    
    for section in section_dict:
        section_dict[section].sort()
    
    return section_dict


def section_averages(students):
    
    section_averages = {}
    
    
    for student in students:
        section = student["section"]
        avg = sum(student["scores"]) / len(student["scores"])
        
        if section not in section_averages:
            section_averages[section] = []
        section_averages[section].append(avg)
    

    for section in section_averages:
        section_averages[section] = round(sum(section_averages[section]) / len(section_averages[section]), 2)
    
    return section_averages


def most_improved(before, after):
    
    gains = []
    for i in range(len(before)):
        before_avg = sum(before[i]["scores"]) / len(before[i]["scores"])
        after_avg = sum(after[i]["scores"]) / len(after[i]["scores"])
        gain = round(after_avg - before_avg, 2)
        gains.append((before[i]["name"], gain))
    
   
    max_gain = max(gain for name, gain in gains)
    
    
    best_students = [name for name, gain in gains if gain == max_gain]
    best_students.sort()
    
    return (best_students[0], max_gain)
    pass


def group_by_section(students):
    pairs = {}
    for student in students:
        section = student["section"]
        name = student["name"]
        if section not in pairs:
            pairs[section] = []
        pairs[section].append(name)  
    return pairs


def section_averages(students):
    averages = {}
    for student in students:
        section = student["section"]
        avg = sum(student["scores"]) / len(student["scores"])
        if section not in averages:
            averages[section] = []
        averages[section].append(avg)
    for section in averages:
        averages[section] = round(sum(averages[section]) / len(averages[section]), 2)
    return averages


def most_improved(before, after):
    gains = []
    for i in range(len(before)):
        before_avg = sum(before[i]["scores"]) / len(before[i]["scores"])
        after_avg = sum(after[i]["scores"]) / len(after[i]["scores"])
        gain = round(after_avg - before_avg, 2)
        gains.append((before[i]["name"], gain))
    print(gains)
    max_gain = max(gain for name, gain in gains)        
