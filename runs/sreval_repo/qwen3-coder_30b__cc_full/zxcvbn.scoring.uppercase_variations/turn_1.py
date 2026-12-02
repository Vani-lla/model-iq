def uppercase_variations(match):
    token = match['token']
    # Count the number of letters in the token
    letter_count = sum(1 for c in token if c.isalpha())
    # If there are no letters, return 1 (no variations)
    if letter_count == 0:
        return 1
    # Each letter can be either upper or lower case, so 2^letter_count possibilities
    return 2 ** letter_count
