def class_stats(scores):
    if not scores:
        return (None, None, None)

    highest = scores[0]
    lowest = scores[0]
    total = 0

    for score in scores:
        if score > highest:
            highest = score
        if score < lowest:
            lowest = score
        total += score

    average = round(total / len(scores), 2)
    return highest, lowest, average
