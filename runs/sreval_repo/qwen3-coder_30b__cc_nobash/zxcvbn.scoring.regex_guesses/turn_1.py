def regex_guesses(match):
    # For regex matches, we estimate guesses based on the pattern complexity
    # and the length of the matched token.

    # Get the regex name to determine pattern type
    regex_name = match.get('regex_name', '')

    if regex_name == 'recent_year':
        # recent_year pattern: 19\d\d|200\d|201\d
        # This matches years from 1900-2019, so 120 possibilities (1900-2019)
        return 120

    # For other regex patterns, we estimate based on the token length
    # and use a reasonable default that's consistent with other pattern types
    token_length = len(match['token'])

    # Use a more conservative approach - for regex matches, 
    # we don't want to overestimate like brute force would
    if token_length == 1:
        return MIN_SUBMATCH_GUESSES_SINGLE_CHAR
    else:
        return MIN_SUBMATCH_GUESSES_MULTI_CHAR
