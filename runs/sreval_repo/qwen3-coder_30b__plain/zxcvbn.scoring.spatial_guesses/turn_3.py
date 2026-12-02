def spatial_guesses(match):
    L = len(match['token'])
    t = match['turns']
    keyboard = match.get('keyboard', 'qwerty')  # Default to qwerty if not specified
    
    # Get layout-specific parameters
    if keyboard == 'qwerty':
        avg_degree = KEYBOARD_AVERAGE_DEGREE
        starting_positions = KEYBOARD_STARTING_POSITIONS
    elif keyboard == 'keypad':
        avg_degree = KEYPAD_AVERAGE_DEGREE
        starting_positions = KEYPAD_STARTING_POSITIONS
    else:
        # For other keyboards, use a conservative estimate
        avg_degree = 3.0  # Average degree for typical keyboards
        starting_positions = 26  # Conservative starting positions
    
    # More sophisticated calculation using layout parameters
    # Base calculation: length * turns for basic pattern estimation
    # Enhanced with keyboard-specific factors
    guesses = L * (t + 1)
    
    # Apply layout-specific adjustments
    if t > 0:
        # For turns, consider the average degree of the keyboard
        # This accounts for how many neighbors each key has on the keyboard
        guesses *= avg_degree
    
    # Adjust for starting positions - more starting positions = more possibilities
    if starting_positions > 0:
        guesses *= starting_positions
    
    # Ensure minimum guesses based on keyboard type
    min_guesses = 1
    if keyboard == 'qwerty':
        min_guesses = 10
    elif keyboard == 'keypad':
        min_guesses = 5
    else:
        min_guesses = 1
    
    return max(guesses, min_guesses)
