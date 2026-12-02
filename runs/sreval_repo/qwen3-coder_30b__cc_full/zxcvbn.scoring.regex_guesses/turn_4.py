def regex_guesses(match):
    # For regex matches, we estimate the number of possible guesses based on:
    # 1. The length of the matched token
    # 2. The specific regex pattern type to determine character set size

    # Handle special cases for known regex patterns
    regex_name = match.get('regex_name', '')

    if regex_name == 'recent_year':
        # For recent_year patterns, estimate guesses as the difference between
        # the matched year and reference year, with minimum threshold applied
        if 'year' in match:
            # Use the same logic as date_guesses for consistency
            from .scoring import REFERENCE_YEAR, MIN_YEAR_SPACE
            year_diff = abs(match['year'] - REFERENCE_YEAR)
            return max(year_diff, MIN_YEAR_SPACE)
        else:
            # Extract year from regex_match if available (this would happen in real matching)
            if 'regex_match' in match and hasattr(match['regex_match'], 'group'):
                try:
                    year_str = match['regex_match'].group(0)
                    year = int(year_str)
                    from .scoring import REFERENCE_YEAR, MIN_YEAR_SPACE
                    year_diff = abs(year - REFERENCE_YEAR)
                    return max(year_diff, MIN_YEAR_SPACE)
                except (ValueError, IndexError):
                    # Fallback if we can't extract a valid year
                    return 1000  # conservative fallback
            else:
                # Fallback for missing year information
                return 1000  # conservative fallback
    elif regex_name == 'alpha_lower':
        # Lowercase letters only: 26 characters
        char_set_size = 26
    elif regex_name == 'alphanumeric':
        # Alphanumeric (lowercase + uppercase + digits): 26 + 26 + 10 = 62 characters
        char_set_size = 62
    else:
        # Default to conservative estimate of 64 possible characters (alphanumeric + symbols)
        char_set_size = 64

    # Calculate guesses using the appropriate character set size
    token_length = len(match.get('token', ''))
    if token_length > 0:
        # Cap at a reasonable limit to prevent extremely large numbers
        guesses = min(char_set_size ** token_length, 10**10)
    else:
        guesses = 1

    return guesses
