def estimate_guesses(match, password):
    # If the match object already contains a 'guesses' value, return it immediately
    if 'guesses' in match:
        return Decimal(match['guesses'])
    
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
    match['guesses'] = guesses
    match['guesses_log10'] = log(guesses, 10)

    return Decimal(guesses)
