def estimate_guesses(match, password):
    # if guesses are already calculated for this match (cached), return them
    if 'guesses' in match and match['guesses'] is not None:
        return Decimal(match['guesses'])

    # calculate guesses based on pattern type using specific estimation functions
    pattern = match.get('pattern')
    if not pattern:
        return Decimal(1)

    estimation_functions = {
        'bruteforce': bruteforce_guesses,
        'dictionary': dictionary_guesses,
        'spatial': spatial_guesses,
        'repeat': repeat_guesses,
        'sequence': sequence_guesses,
        'regex': regex_guesses,
        'date': date_guesses,
    }

    if pattern not in estimation_functions:
        return Decimal(1)

    # Get the base guesses from the specific function
    guesses = estimation_functions[pattern](match)

    # Apply minimums based on token length (but only for new calculations, not cached)
    min_guesses = 1
    token_length = len(match.get('token', ''))
    if token_length < len(password):
        if token_length == 1:
            min_guesses = MIN_SUBMATCH_GUESSES_SINGLE_CHAR
        else:
            min_guesses = MIN_SUBMATCH_GUESSES_MULTI_CHAR

    # Ensure minimum requirements are met
    final_guesses = max(guesses, min_guesses)

    # Update the match object with the final number of guesses and its base-10 logarithm
    match['guesses'] = final_guesses
    match['guesses_log10'] = log(final_guesses, 10)

    return Decimal(final_guesses)
