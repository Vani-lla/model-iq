def regex_guesses(match):
    """
    Calculate the number of guesses for a regex match.
    
    Args:
        match (dict): A dictionary containing regex match information including:
                     - 'regex_name': Type of regex match
                     - 'regex_match': Regex match object with group(0) method
                     - 'token': The matched token (for fallback calculation)
    
    Returns:
        int: The computed number of guesses as an integer
    """
    if match['regex_name'] == 'recent_year':
        # conservative estimate of year space: num years from REFERENCE_YEAR.
        # if year is close to REFERENCE_YEAR, estimate a year space of
        # MIN_YEAR_SPACE.
        year_space = abs(int(match['regex_match'].group(0)) - REFERENCE_YEAR)
        year_space = max(year_space, MIN_YEAR_SPACE)
        return year_space
    else:
        # For any other regex types, return a simple fallback
        return len(match.get('token', '')) + 1
