def compare(game, guess):
    return [abs(g - g_) for g, g_ in zip(game, guess)]