def regex_guesses(match):
    token = match.get('token', '')
    if not token:
        return 1
    
    # Define character classes and their sizes
    char_classes = {
        r'[a-z]': 26,      # lowercase letters
        r'[A-Z]': 26,      # uppercase letters
        r'[0-9]': 10,      # digits
        r'[a-zA-Z]': 52,   # both cases of letters
        r'[a-zA-Z0-9]': 62, # alphanumeric
        r'[\W_]': 30,      # common non-word characters (approximation)
    }
    
    # Check for known character classes in the regex pattern
    pattern = match.get('regex', '')
    
    # Simple approach: if we have a simple character class, use its size
    # This is a simplified implementation - in practice, more complex regex 
    # patterns would need more sophisticated parsing
    
    if pattern in char_classes:
        return char_classes[pattern] ** len(token)
    
    # For more complex patterns or unknown patterns, fall back to a reasonable estimate
    # This could be expanded with more sophisticated regex analysis
    if '[a-z]' in pattern:
        return 26 ** len(token)
    elif '[A-Z]' in pattern:
        return 26 ** len(token)
    elif '[0-9]' in pattern:
        return 10 ** len(token)
    elif '[a-zA-Z]' in pattern:
        return 52 ** len(token)
    elif '[a-zA-Z0-9]' in pattern:
        return 62 ** len(token)
    
    # Default case - if we can't determine the character class, 
    # use a reasonable approximation based on token length
    return len(token) + 1
