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
    
    # Adjust for shifted keys
    # For each character in the token, if it could be shifted, we multiply by 2
    # (assuming each character has a 50% chance of being shifted or not)
    shifted_factor = 1
    for char in match['token']:
        # Check if the character is typically shifted (uppercase letters, symbols)
        if char.isupper() or not char.isalpha():
            shifted_factor *= 2
    
    return guesses * shifted_factor
