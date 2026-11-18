import re

def split_words(txt):
    words = txt.split()
    if len(words) == 1:
        words = txt.split(',')
        if len(words) == 1:
            return sum(1 for i, c in enumerate(txt) if c.islower() and ord(c) % 2 == 1)
        else:
            return words
    else:
        return words