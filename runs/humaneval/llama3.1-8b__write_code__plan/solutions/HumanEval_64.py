import string

def vowels_count(s):
    def is_vowel(c):
        return c.lower() in 'aeiouy'
    count = 0
    for i, c in enumerate(s):
        if is_vowel(c):
            count += 1
        elif c.lower() == 'y' and i == len(s) - 1:
            count += 1
    return count
