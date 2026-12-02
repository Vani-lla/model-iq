def uppercase_variations(match):
    word = match['token']
    
    # If the word is entirely lowercase or matches its lowercase form, return 1
    if word.islower() or word == word.lower():
        return 1
    
    # Count uppercase and lowercase letters
    U = sum(1 for c in word if c.isupper())
    L = sum(1 for c in word if c.islower())
    
    # Calculate variations by summing combinations
    variations = 0
    for i in range(1, min(U, L) + 1):
        variations += nCk(U + L, i)
    
    return variations
