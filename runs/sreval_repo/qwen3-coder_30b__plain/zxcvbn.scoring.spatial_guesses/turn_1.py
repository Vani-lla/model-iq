def spatial_guesses(match):
    # get the keyboard graph for the pattern
    if match['graph'] == 'qwerty':
        keyboard = ADJACENCY_GRAPHS['qwerty']
        degree = KEYBOARD_AVERAGE_DEGREE
        starting_positions = KEYBOARD_STARTING_POSITIONS
    elif match['graph'] == 'keypad':
        keyboard = ADJACENCY_GRAPHS['keypad']
        degree = KEYPAD_AVERAGE_DEGREE
        starting_positions = KEYPAD_STARTING_POSITIONS
    else:
        # if we don't have the graph, fall back to a default
        keyboard = ADJACENCY_GRAPHS['qwerty']
        degree = KEYBOARD_AVERAGE_DEGREE
        starting_positions = KEYBOARD_STARTING_POSITIONS

    # get the length of the token
    n = len(match['token'])
    
    # if the token is only one character, return the number of starting positions
    if n == 1:
        return starting_positions
    
    # calculate the number of possible paths of length n on the keyboard graph
    # this is a simplified estimation - in reality, this would involve more complex
    # graph traversal calculations
    
    # for each position in the token, we have a certain number of choices
    # based on the average degree of the graph and the length of the path
    guesses = starting_positions * (degree ** (n - 1))
    
    # apply minimum guess constraints
    min_guesses = MIN_SUBMATCH_GUESSES_MULTI_CHAR + 1
    return max(guesses, min_guesses)
