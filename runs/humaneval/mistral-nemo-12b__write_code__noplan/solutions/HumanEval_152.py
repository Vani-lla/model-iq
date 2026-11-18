def compare(game, guess):
    return [abs(g - g) for g, g in zip(game, guess)]