def estimate_guesses(match, password):
    estimation_functions = {
        'bruteforce': bruteforce_guesses,
        'dictionary': dictionary_guesses,
        'spatial': spatial_guesses,
        'repeat': repeat_guesses,
        'sequence': sequence_guesses,
        'regex': regex_guesses,
        'date': date_guesses,
    }

    guesses = estimation_functions[match['pattern']](match)
    
    # Ensure guesses is at least the minimum
    if match['pattern'] == 'bruteforce':
        guesses = max(guesses, MIN_SUBMATCH_GUESSES_SINGLE_CHAR)
    else:
        guesses = max(guesses, MIN_SUBMATCH_GUESSES_MULTI_CHAR)
    
    # Convert to Decimal
    guesses = Decimal(guesses)
    
    # Update the match object with the final number of guesses and its base-10 logarithm
    match['guesses'] = guesses
    match['guesses_log10'] = log(guesses, 10)
    
    return guesses
