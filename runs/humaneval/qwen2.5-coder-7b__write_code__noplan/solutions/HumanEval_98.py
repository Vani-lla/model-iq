import re

def count_upper(s):
    # Define the set of uppercase vowels
    uppercase_vowels = set('AEIOU')
    # Initialize the count to 0
    count = 0
    # Iterate over the string with index
    for i, char in enumerate(s):
        # Check if the index is even and the character is an uppercase vowel
        if i % 2 == 0 and char in uppercase_vowels:
            count += 1
    return count
