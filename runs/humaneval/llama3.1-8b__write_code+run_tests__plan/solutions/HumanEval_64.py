import string

def vowels_count(s):
    def is_vowel(c):
        return c.lower() in 'aeiouy'
    count = 0
    for c in s:
        if is_vowel(c):
            count += 1
        elif c.lower() == 'y' and s[-1].lower() == 'y':
            count += 1
    return count
