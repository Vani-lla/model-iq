def uppercase_variations(match):
    word = match['token']
    
    # If the word is entirely lowercase or matches its lowercase form, return 1
    if word.islower() or word == word.lower():
        return 1
    
    # Check if word starts with uppercase, ends with uppercase, or is all uppercase
    if (word[0].isupper() and word[-1].isupper()) or word.isupper():
        return 2
    
    # Count uppercase and lowercase letters
    U = sum(1 for c in word if c.isupper())
    L = sum(1 for c in word if c.islower())
    
    # Calculate variations by summing combinations
    variations = 0
    for i in range(1, min(U, L) + 1):
        variations += nCk(U + L, i)
    
    return variations
