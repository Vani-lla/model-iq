def regex_guesses(match):
    # For regex matches, we estimate the number of possible guesses based on:
    # 1. The length of the matched token
    # 2. The specific regex pattern type to determine character set size

    token_length = len(match['token'])

    # Check if this is a special year case that should be handled by date_guesses logic
    if match.get('regex_name') == 'recent_year':
        # For recent_year patterns, we need to return the year difference
        # This is a special case - in practice, the matching process would 
        # extract the year and add it to the match object
        if 'year' in match:
            # Use the same logic as date_guesses for consistency
            year_diff = abs(match['year'] - REFERENCE_YEAR)
            return max(year_diff, MIN_YEAR_SPACE)
        else:
            # Fallback: return a reasonable estimate for a 4-digit year
            return 1000  # conservative fallback

    # Determine character set size based on regex pattern name
    regex_name = match.get('regex_name', '')

    if regex_name == 'alpha_lower':
        # Lowercase letters only: 26 characters
        char_set_size = 26
    elif regex_name == 'alphanumeric':
        # Alphanumeric (lowercase + uppercase + digits): 26 + 26 + 10 = 62 characters
        char_set_size = 62
    else:
        # Default to conservative estimate of 64 possible characters (alphanumeric + symbols)
        char_set_size = 64

    # Calculate guesses using the appropriate character set size
    if token_length > 0:
        # Cap at a reasonable limit to prevent extremely large numbers
        guesses = min(char_set_size ** token_length, 10**10)
    else:
        guesses = 1

    return guesses
