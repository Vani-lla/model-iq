import re

def split_words(txt):
    # Split on whitespace
    words = txt.split()
    if words:
        return words

    # Split on commas
    words = txt.split(',')
    if words:
        return words

    # Count odd-position lowercase letters
    count = 0
    for i, char in enumerate(txt):
        if char.islower() and ord(char) - ord('a') % 2 == 1:
            count += 1
    return count