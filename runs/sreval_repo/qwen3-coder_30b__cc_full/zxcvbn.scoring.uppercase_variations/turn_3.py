def uppercase_variations(match):
    token = match['token']
    # If the word is all lowercase or matches its lowercase form, return 1
    if ALL_LOWER.match(token) or token.lower() == token:
        return 1

    # Check if word starts with uppercase, ends with uppercase, or is all uppercase
    if (START_UPPER.match(token) or END_UPPER.match(token) or ALL_UPPER.match(token)):
        return 2

    # For other cases, return 2^letter_count possibilities
    letter_count = sum(1 for c in token if c.isalpha())
    if letter_count == 0:
        return 1
    return 2 ** letter_count
