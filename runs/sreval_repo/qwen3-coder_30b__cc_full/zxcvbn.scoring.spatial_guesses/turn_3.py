def spatial_guesses(match):
    L = len(match['token'])
    t = match['turns']
    # Simple calculation using only length and turns
    # Base calculation: length * turns for basic pattern estimation
    guesses = L * (t + 1)
    return guesses
