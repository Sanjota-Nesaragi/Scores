def process_scores(scores):
    total = sum(scores)
    avg = total / len(scores)
    maximum = max(scores)
    minimum = min(scores)
    return total, avg, maximum, minimum


if __name__ == "__main__":
    # Predefined scores
    scores = [60, 75, 80, 90, 55]

    total, avg, maximum, minimum = process_scores(scores)

    print("Scores:", scores)
    print("Sum of scores:", total)
    print("Average of scores:", avg)
    print("Maximum score:", maximum)
    print("Minimum score:", minimum)
