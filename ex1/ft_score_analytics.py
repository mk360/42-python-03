import sys

if __name__ == "__main__":
    scores: list[int] = []
    index = 1
    while index < len(sys.argv):
        try:
            new_score = int(sys.argv[index])
            scores.append(new_score)
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[index]}'")
        index += 1
    if len(scores) == 0:
        print("No scores provided. Usage: python3 ", end="")
        print("ft_score_analytics.py <score1> <score2>...")
    else:
        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores, 0)}")
        print(f"Average score: {sum(scores, 0) / len(scores)}")
        print(f"High score: {max(scores)}")
        print(f"Low score: {min(scores)}")
        print(f"Score range: {max(scores) - min(scores)}")
