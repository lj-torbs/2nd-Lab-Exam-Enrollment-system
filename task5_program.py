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

# write your program below

def format_name(last, first):
    last = " ".join(last.split()).title()
    first = " ".join(first.split()).title()
    return f"{last}, {first}"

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
    
# This read the student records
n = int(input())

students = []


for _ in range(n):
    line = input().strip()

    name_part, scores_part = line.split(";")

    last, first = name_part.split(",", 1)
    name = format_name(last, first)

    scores = [int(score.strip()) for score in scores_part.split(",")]

    average = round(sum(scores) / len(scores), 2)

    students.append({
       "name": name,
       "average": average
    })

#Sorted by average from highest first then name A-Z

students.sort(key=lambda student: (-student["average"], student["name"]))

#Display the ranking includinh ties

rank = 0
previous_average = None

for index, student in enumerate(students):
    average = student["average"]

    if average != previous_average:
        rank = index + 1

    grade = letter_grade(average)

    print(f"{rank}. {student['name']} | {average:.2f} | {grade}")

    previous_average = average

print("---")

#Class Average

class_average = round(
   sum(student["average"] for student in students) / n, 2
)

print(f"Class average: {class_average:.2f}")


#Highest student
highest = students[0]
highest_name = highest["name"].replace(", ", ", ")

print(f"Highest: {highest_name} ({highest['average']:.2f})")


#Passed and Failed
passed = sum(1 for student in students if student["average"] >= 60)

failed = n - passed

print(f"Passed: {passed} Failed: {failed}")

