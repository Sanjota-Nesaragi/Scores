def process_scores(scores):
    total = sum(scores)
    avg = total / len(scores)
    return total, avg


if __name__ == "__main__":
    # Predefined scores (you can change values)
    scores = [60, 75, 80, 90, 55]

    total, avg = process_scores(scores)

    print("Scores:", scores)
    print("Sum of scores:", total)
    print("Average of scores:", avg)
