import collections

def histogram(test):
    # Split the input string into a list of letters
    letters = test.split()

    # Count the occurrence of each letter
    letter_counts = collections.Counter(letters)

    # Find the maximum count
    max_count = max(letter_counts.values())

    # Get all letters with the maximum count
    result = {letter: count for letter, count in letter_counts.items() if count == max_count}

    return result