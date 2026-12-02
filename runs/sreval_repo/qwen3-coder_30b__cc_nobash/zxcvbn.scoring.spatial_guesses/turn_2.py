def spatial_guesses(match):
    # For spatial patterns, we calculate guesses based only on:
    # 1. Pattern length (L)
    # 2. Number of turns (t)
    # This ignores keyboard type and shifted keys as requested

    guesses = 0
    L = len(match['token'])
    t = match['turns']

    # Use fixed values that represent typical keyboard patterns
    # These are constants that don't depend on specific keyboard types
    s = 30  # average starting positions (approximate)
    d = 6   # average degree (number of adjacent keys)

    # estimate the number of possible patterns w/ length L or less with t turns
    # or less.
    for i in range(2, L + 1):
        possible_turns = min(t, i - 1) + 1
        for j in range(1, possible_turns):
            guesses += nCk(i - 1, j - 1) * s * pow(d, j)
    return guesses
