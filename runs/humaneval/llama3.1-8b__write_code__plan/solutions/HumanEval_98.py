import string

def is_uppercase_vowel(c):
    return c in string.ascii_uppercase and c in 'AEIOU'

def is_even_index(i):
    return i % 2 == 0

def count_upper(s):
    return sum(1 for i, c in enumerate(s) if is_even_index(i) and is_uppercase_vowel(c))