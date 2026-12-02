def estimate_guesses(match, password):
    """Estimate the number of guesses required to crack a password based on a match object."""
    
    # Get the pattern type from the match
    pattern = match.get('pattern', '')
    
    # Handle different pattern types
    if pattern == 'bruteforce':
        # For bruteforce patterns, use the cardinality of the character set
        token = match.get('token', '')
        if not token:
            return 1
            
        # Estimate character set size based on token content
        charset_size = 0
        if re.search(r'[a-z]', token):
            charset_size += 26
        if re.search(r'[A-Z]', token):
            charset_size += 26
        if re.search(r'[0-9]', token):
            charset_size += 10
        if re.search(r'[!@#$%^&*()_+\-=\[\]{};\'\\:"|,.<>\/?]', token):
            charset_size += 32
            
        # If no characters found, default to a reasonable estimate
        if charset_size == 0:
            charset_size = 95  # Standard ASCII printable characters
            
        guesses = charset_size ** len(token)
        
    elif pattern == 'dictionary':
        # For dictionary patterns, use the dictionary size and other factors
        guesses = match.get('guesses', 1)
        
    elif pattern == 'date':
        # For date patterns, estimate based on year range and format variations
        guesses = match.get('guesses', 1)
        
    elif pattern == 'repeat':
        # For repeat patterns, use the base character set size raised to the power of repetition count
        token = match.get('token', '')
        if not token:
            return 1
            
        # Estimate base character set size (simplified approach)
        base_charset_size = 0
        if re.search(r'[a-z]', token):
            base_charset_size += 26
        if re.search(r'[A-Z]', token):
            base_charset_size += 26
        if re.search(r'[0-9]', token):
            base_charset_size += 10
            
        if base_charset_size == 0:
            base_charset_size = 95
            
        # For repeats, we need to consider the repetition count
        repeat_count = match.get('repeat_count', 1)
        guesses = base_charset_size ** repeat_count
        
    elif pattern == 'sequence':
        # For sequence patterns (like abc, 123), estimate based on sequence length and character set
        token = match.get('token', '')
        if not token:
            return 1
            
        # Estimate the number of possible sequences
        # This is a simplified approach - in practice this would be more complex
        guesses = len(token) * 26  # Rough estimate for alphabetical sequences
        
    else:
        # Default case - use the guesses value from the match if available
        guesses = match.get('guesses', 1)
        
    return Decimal(guesses)
