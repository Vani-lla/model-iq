import collections

def histogram(test):
    # Split the input string into a list of letters
    letters = test.split()

    # Count the occurrence of each letter
    letter_counts = collections.Counter(letters)

    # Find the maximum count
    max_count = max(letter_counts.values())

    # Get all letters with the maximum count
    max_letters = [letter for letter, count in letter_counts.items() if count == max_count]

    # Return the result
    return {letter: count for letter, count in letter_counts.items() if count == max_count}

# Test the function
print(histogram('a b c'))
print(histogram('a b b a'))
print(histogram('a b c a b'))
print(histogram('b b b b a'))
print(histogram(''))