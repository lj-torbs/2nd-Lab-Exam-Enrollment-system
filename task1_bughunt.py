# Task 1: Bug hunt (10 points)
#
# class_stats(scores) must return three things for a list of scores:
#     (highest, lowest, average)
# The average is rounded to 2 decimals. Example: class_stats([70, 80, 90]) gives (90, 70, 80.0).
#
# The function below was written by a tired classmate and it gives wrong answers.
# There are THREE or more mistakes. Run the tests, find them all, and fix them.
# Keep the function name and its parameter. Do not call input() in this file.
#
# Your commit message must say what the bugs were (example: "Fix class_stats bugs: ...").

def  class_stats(scores):
    if not scores:
        raise ValueError("scores must no be empty")

    highest = scores[0]
    lowest = scores[0]
    total = scores[0]

    for score in scores[1:]:
        if score > highest:
            highest = score
        if score < lowest:
            lowest = score
        total += score
    
    average = round(total / len(scores), 2)
    return highest, lowest, average        

if __name__ == "__main__":
    assert class_stats([70, 80, 90]) == (90, 70, 80.0)
    assert class_stats([85]) == (85, 85, 85.0)
    assert class_stats([70, 71, 72]) == (72, 70, 71.0)
    assert class_stats([-10, -20, -30]) == (-10, -30, -20.0)
    assert class_stats([100, 99, 98, 97]) == (100, 97, 98.5)
    print("All tests passed!")