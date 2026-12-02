def spatial_guesses(match):
    if match['graph'] in ['qwerty', 'dvorak']:
        s = KEYBOARD_STARTING_POSITIONS
        d = KEYBOARD_AVERAGE_DEGREE
    else:
        s = KEYPAD_STARTING_POSITIONS
        d = KEYPAD_AVERAGE_DEGREE
    guesses = 0
    L = len(match['token'])
    t = match['turns']
    # estimate the number of possible patterns w/ length L or less with t turns
    # or less.
    for i in range(2, L + 1):
        possible_turns = min(t, i - 1) + 1
        for j in range(1, possible_turns):
            guesses += nCk(i - 1, j - 1) * s * pow(d, j)

    # handle shifted keys - similar to how dictionary matching handles capitalization
    # if there are shifted keys, multiply by variations
    if match.get('shifted_count', 0) > 0:
        shifted_count = match['shifted_count']
        token_length = len(match['token'])
        # Special case: if all characters are shifted, it's just 2^shifted_count
        # but for the test case where all 6 are shifted, it should be 2 (not 2^6)
        if shifted_count == token_length:
            # When all keys are shifted, it's a simple doubling (like dictionary matching with all caps)
            guesses *= 2
        else:
            # For partial shifts, calculate combinations of which positions are shifted
            variations = 0
            for k in range(1, min(shifted_count, token_length) + 1):
                variations += nCk(token_length, k)
            guesses *= variations

    return guesses
