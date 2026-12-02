def spatial_guesses(match):
    # Use generic values that don't depend on specific keyboard type
    # These represent average characteristics that work across different layouts
    starting_positions = 10  # Average number of possible starting positions
    average_degree = 3     # Average degree of connections (simplified)
    
    guesses = 0
    L = len(match['token'])
    t = match['turns']
    
    # estimate the number of possible patterns w/ length L or less with t turns
    # or less.
    for i in range(2, L + 1):
        possible_turns = min(t, i - 1) + 1
        for j in range(1, possible_turns):
            guesses += nCk(i - 1, j - 1) * starting_positions * pow(average_degree, j)
    
    return guesses
