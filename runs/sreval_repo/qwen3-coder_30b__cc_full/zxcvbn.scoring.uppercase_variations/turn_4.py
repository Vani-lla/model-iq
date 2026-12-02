def uppercase_variations(match):
    token = match['token']
    # If the word is all lowercase or matches its lowercase form, return 1
    if ALL_LOWER.match(token) or token.lower() == token:
        return 1

    # Check if word starts with uppercase, ends with uppercase, or is all uppercase
    if (START_UPPER.match(token) or END_UPPER.match(token) or ALL_UPPER.match(token)):
        return 2

    # For all other cases, compute using combinations
    # Count uppercase and lowercase letters
    U = sum(1 for c in token if c.isupper())
    L = sum(1 for c in token if c.islower())

    # Calculate variations by summing combinations of choosing at least one letter to change case
    variations = 0
    # We want to choose 1 to (min(U,L)) letters to change case
    for i in range(1, min(U, L) + 1):
        variations += nCk(U + L, i)

    return variations
