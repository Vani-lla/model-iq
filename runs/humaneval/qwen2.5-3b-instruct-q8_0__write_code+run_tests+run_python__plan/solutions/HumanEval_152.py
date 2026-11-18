def compare(game, guess):
    results = []
    for i in range(len(game)):
        results.append(abs(game[i] - guess[i]))
    return results