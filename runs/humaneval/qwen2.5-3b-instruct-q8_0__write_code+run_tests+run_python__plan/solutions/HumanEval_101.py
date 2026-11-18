def words_string(s):
    # Initialize an empty list to store the words.
    words = []

    # Replace commas with spaces to unify the separators.
    s = s.replace(',', ' ')

    # Split the string into a list of words based on spaces.
    words = s.split()

    # Return the list of words.
    return words