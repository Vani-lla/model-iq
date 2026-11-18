def compare(game, guess):
    differences = []
    for i in range(len(game)):
        difference = abs(game[i] - guess[i])
        differences.append(difference)
    return differences
