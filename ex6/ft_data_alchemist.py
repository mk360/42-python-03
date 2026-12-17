import random

if __name__ == "__main__":
    players_list = ["alice", "Bob", "charlie", "Daniella", "Elena",
                    "Farid", "Gontrand", "henriette", "harry",
                    "Irene", "jamal"]
    print(f"Initial list: {players_list}")
    capitalized = [x.capitalize() for x in players_list]
    print(f"All players capitalized: {capitalized}")
    players = [ply for ply in players_list if ply.capitalize() == ply]
    print(f"Valid players: {players}")
    scores: dict[str, int] = {}
    score_sum = 0
    for name in players:
        score = random.randrange(0, 999)
        score_sum += score
        scores[name] = score
    print(f"Scores dict: {scores}")
    average = score_sum / len(players)
    print(f"Score average is {average}")
    high_scores = {player: scores[player] for player in scores
                   if scores[player] >= average}
    print(f"High scores: {high_scores}")
