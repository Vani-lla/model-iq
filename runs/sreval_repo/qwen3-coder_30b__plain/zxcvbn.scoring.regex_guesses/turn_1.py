def regex_guesses(match):
    # get the regex pattern and the token
    pattern = match['regex']
    token = match['token']
    
    # for now, we'll use a simple approach: 
    # estimate guesses based on the length of the token and typical regex patterns
    # this is a simplified estimation - in practice, this would require more complex regex analysis
    
    # if we have a known pattern type, use that
    if match.get('regex_name') == 'recent_year':
        # for recent years, estimate based on year range
        # assuming a reasonable range around reference year
        guesses = 100  # arbitrary but reasonable for year patterns
    else:
        # for other regex patterns, estimate based on token length and character set
        # this is a simplified approach - in reality, we'd need to analyze the actual regex pattern
        if len(token) == 1:
            guesses = 10  # assuming at least 10 possible characters for single char matches
        else:
            # for longer tokens, estimate based on typical character set sizes
            # this is a rough approximation - real implementation would be more complex
            guesses = BRUTEFORCE_CARDINALITY ** len(token)
    
    # apply minimum guess requirements
    if len(token) == 1:
        min_guesses = MIN_SUBMATCH_GUESSES_SINGLE_CHAR + 1
    else:
        min_guesses = MIN_SUBMATCH_GUESSES_MULTI_CHAR + 1
    
    return max(guesses, min_guesses)
