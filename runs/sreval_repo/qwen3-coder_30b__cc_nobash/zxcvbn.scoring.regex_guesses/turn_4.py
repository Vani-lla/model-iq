def regex_guesses(match):
    # For regex matches, we estimate guesses based on the pattern complexity
    # and the length of the matched token.

    # Get the regex name to determine pattern type
    regex_name = match.get('regex_name', '')

    if regex_name == 'recent_year':
        # recent_year pattern: 19\d\d|200\d|201\d
        # For this pattern, we estimate guesses based on the difference 
        # between the matched year and reference year, with minimum threshold
        token = match['token']
        if len(token) == 4 and token.isdigit():
            matched_year = int(token)
            # Calculate the difference from reference year with minimum threshold
            year_space = max(abs(matched_year - REFERENCE_YEAR), MIN_YEAR_SPACE)
            # Return the year space as the number of guesses (conservative estimate)
            return int(year_space)
        else:
            # Fallback for other cases
            return 120

    # For other regex patterns, we estimate based on the token length and character classes
    token_length = len(match['token'])

    # If we can determine the character set from the regex pattern, use that
    # For now, we'll check for common simple cases like digit-only, letter-only patterns

    # Check if this is a digit-only pattern (like \d+)
    token = match['token']
    if token.isdigit():
        # All digits - 10 possible characters
        return int(10 ** token_length)

    # Check if this is all lowercase letters
    if token.islower() and token.isalpha():
        # All lowercase letters - 26 possible characters  
        return int(26 ** token_length)

    # Check if this is all uppercase letters
    if token.isupper() and token.isalpha():
        # All uppercase letters - 26 possible characters
        return int(26 ** token_length)

    # For mixed case or other patterns, use a conservative estimate
    # Use the minimum guesses for submatches to avoid overestimation
    if token_length == 1:
        return int(MIN_SUBMATCH_GUESSES_SINGLE_CHAR)
    else:
        return int(MIN_SUBMATCH_GUESSES_MULTI_CHAR)
